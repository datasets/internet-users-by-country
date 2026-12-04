// Fetches the sources into archive/ and records each file's size and SHA-256 in archive/sources.json.
//   ITU (own files, the producer):
//     - "SDG 17.8.1" xlsx: proportion of individuals using the Internet, by country and year (ITU, for the UN SDG database)
//     - "Key ICT indicator aggregates" xlsx: world, regional and income-group per-100 figures for internet use,
//       mobile-cellular, fixed broadband and active mobile broadband (the Facts and Figures workbook)
//     - "SDG 9.c.1" xlsx: used only for the UN M49 -> ISO 3166 alpha-3 code list of the SDG files
//   World Bank WDI API (republishes ITU's World Telecommunication/ICT Indicators database):
//     - IT.CEL.SETS.P2 mobile-cellular subscriptions per 100, IT.NET.BBND.P2 fixed broadband subscriptions per 100
//       (ITU's own country-level per-100 series sit only behind datahub.itu.int, which answers 403 to scripted requests)
//     - IT.NET.USER.ZS internet users, kept only as a cross-check of ITU's own file
// ITU file names change by year, so the links are read from ITU's pages.
// Run from the dataset root: node scripts/fetch.mjs
import { writeFileSync, readFileSync, existsSync } from "node:fs";
import { createHash } from "node:crypto";

const UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)";
const ITU = "https://www.itu.int";
const WB = "https://api.worldbank.org/v2";

async function get(url, tries = 4) {
  let err;
  for (let i = 0; i < tries; i++) {
    try {
      const res = await fetch(url, { headers: { "User-Agent": UA }, signal: AbortSignal.timeout(90000) });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return Buffer.from(await res.arrayBuffer());
    } catch (e) { err = e; await new Promise((r) => setTimeout(r, 2000 * (i + 1))); }
  }
  throw new Error(`${url}: ${err.message}`);
}
const links = (html) => [...html.matchAll(/href="([^"]+\.xlsx)"/gi)].map((m) => decodeURIComponent(m[1].replace(/&#58;/g, ":")));
const pick = (html, re, what) => {
  const l = links(html).filter((u) => re.test(u));
  if (l.length !== 1) throw new Error(`expected one ${what} link, found ${JSON.stringify(l)}`);
  return new URL(l[0], ITU).href;
};

const old = existsSync("archive/sources.json") ? JSON.parse(readFileSync("archive/sources.json", "utf8")) : { files: [] };
const files = [];
async function save(name, url, { required = true, transform } = {}) {
  let buf;
  try { buf = await get(url); if (transform) buf = transform(buf); }
  catch (e) {
    if (required) throw e;
    console.warn(`kept archived copy of ${name}: ${e.message}`);
    const prev = old.files.find((f) => f.name === name);
    if (prev) files.push(prev);
    return null;
  }
  writeFileSync(`archive/${name}`, buf);
  files.push({ name, url, bytes: buf.length, sha256: createHash("sha256").update(buf).digest("hex") });
  console.log(name, buf.length);
  return buf;
}

// ITU pages (linked files change name each edition). The pages are archived for provenance; failing to refetch one is not fatal.
const factsUrl = `${ITU}/en/ITU-D/Statistics/Pages/facts/default.aspx`;
const sdgUrl = `${ITU}/en/ITU-D/Statistics/Pages/SDGs-ITU-ICT-indicators.aspx`;
const facts = (await save("itu-facts-and-figures-page.html", factsUrl)).toString("utf8");
const sdg = (await save("itu-sdg-page.html", sdgUrl)).toString("utf8");
await save("itu-key-ict-indicator-aggregates.xlsx", pick(facts, /Key_ICT_indicator_aggregates/i, "aggregates workbook"));
await save("itu-sdg-17.8.1-internet-users.xlsx", pick(sdg, /SDG\s*17\.8\.1/i, "SDG 17.8.1 workbook"));
await save("itu-sdg-9.c.1-mobile-coverage.xlsx", pick(sdg, /SDG\s*9\.c\.1/i, "SDG 9.c.1 workbook"));
await save("itu-website-terms-of-use.html", `${ITU}/en/about/Pages/terms-of-use.aspx`, { required: false });

// World Bank WDI (ITU series), 2000 onwards, paged so that no single request is large.
async function wbSeries(ind) {
  const rows = [];
  let meta, pages = 1;
  for (let p = 1; p <= pages; p++) {
    const j = JSON.parse((await get(`${WB}/country/all/indicator/${ind}?format=json&per_page=1000&date=2000:2030&page=${p}`)).toString("utf8"));
    meta = j[0]; pages = meta.pages; rows.push(...j[1]);
  }
  const info = JSON.parse((await get(`${WB}/indicator/${ind}?format=json`)).toString("utf8"))[1][0];
  return Buffer.from(JSON.stringify({ lastupdated: meta.lastupdated, indicator: info, data: rows.map((r) => ({ iso3: r.countryiso3code, id: r.country.id, country: r.country.value, year: +r.date, value: r.value })) }) + "\n");
}
for (const [ind, name] of [["IT.CEL.SETS.P2", "wb-mobile-cellular-subscriptions-per-100.json"], ["IT.NET.BBND.P2", "wb-fixed-broadband-subscriptions-per-100.json"], ["IT.NET.USER.ZS", "wb-internet-users-pct.json"]]) {
  const buf = await wbSeries(ind);
  writeFileSync(`archive/${name}`, buf);
  files.push({ name, url: `${WB}/country/all/indicator/${ind}?format=json&per_page=1000&date=2000:2030 (all pages, reduced to iso3,id,country,year,value)`, bytes: buf.length, sha256: createHash("sha256").update(buf).digest("hex") });
  console.log(name, buf.length);
}
await save("wb-countries.json", `${WB}/country?format=json&per_page=400`);
await save("wb-datasets-licence.html", "https://datacatalog.worldbank.org/public-licenses", { required: false });
await save("wb-terms-of-use-for-datasets.html", "https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets", { required: false });

writeFileSync("archive/sources.json", JSON.stringify({ retrieved: new Date().toISOString().slice(0, 10), files }, null, 2) + "\n");
