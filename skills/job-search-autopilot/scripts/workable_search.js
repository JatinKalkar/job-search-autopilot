// Workable job-board sweep: run inside a jobs.workable.com tab with the browser's
// javascript tool (it uses a same-origin fetch, so it must run on that site).
//
// It queries the board's JSON feed for every title x place, keeps postings whose location
// text names an allowed place (the candidate's country, "Worldwide", their region...), and returns
// one line per unique posting plus counts for the summary.
//
// The feed (/api/v1/jobs) is undocumented and may change. If it errors, fall back to the
// search page: https://jobs.workable.com/search?query=<title>&workplace=remote
//
// Fill in the CONFIG block from the candidate's profile, then paste the whole file as the script.
// It is blank on purpose, and the script stops if you leave it that way.
//
// Example for a nurse in Ireland who would also work in the UK:
//   titles:   ["staff nurse", "clinical nurse manager"],
//   searches: [{ workplace: "", location: "Dublin" }, { workplace: "", location: "London" }],
//   allowedPlaces: ["ireland", "dublin", "united kingdom", "london"],
// Example for remote work from Brazil: workplace "remote" with location "", and
//   allowedPlaces: ["brazil", "latin america", "latam", "worldwide", "anywhere", "global"],

const CONFIG = {
  titles: [],        // target and alternative titles from the profile
  // Each search: workplace "remote" | "hybrid" | "on_site" | "" and an optional location.
  searches: [],
  allowedPlaces: [], // keep postings whose location names one of these, matched as whole words
  excludeTitleWords: [], // optional: drop titles containing these whole words, e.g. ["intern"]
  dayRange: 7,
  delayMs: 400, // be polite between requests
};

// Whole words only, in any alphabet: "india" must not match "Indiana".
const wordsPattern = (words) => new RegExp(
  `(?<![\\p{L}\\p{N}])(${words.map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|")})(?![\\p{L}\\p{N}])`, "iu");

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function workableSweep(cfg) {
  const missing = ["titles", "searches", "allowedPlaces"].filter((k) => !cfg[k].length);
  if (missing.length) throw new Error(`Fill in CONFIG from the profile first: ${missing.join(", ")}`);
  const allowed = wordsPattern(cfg.allowedPlaces);
  const exclude = cfg.excludeTitleWords.length ? wordsPattern(cfg.excludeTitleWords) : null;
  const seen = new Map();
  let fetched = 0, restricted = 0, excluded = 0;
  const errors = [];

  for (const title of cfg.titles) {
    for (const s of cfg.searches) {
      const params = new URLSearchParams({ query: title, day_range: String(cfg.dayRange) });
      if (s.workplace) params.set("workplace", s.workplace);
      if (s.location) params.set("location", s.location);
      try {
        const res = await fetch(`/api/v1/jobs?${params}`, { headers: { Accept: "application/json" } });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();
        for (const job of data.jobs || []) {
          fetched++;
          // Only the place part of the URL: the rest holds the title and company name.
          const slugPlace = decodeURIComponent(((job.url || "").match(/-in-(.+?)-at-/) || [])[1] || "")
            .replace(/-/g, " ");
          const where = [
            JSON.stringify(job.location || ""), JSON.stringify(job.locations || ""), slugPlace,
          ].join(" ");
          const company = (job.company && (job.company.title || job.company.name)) || "";
          const key = `${(job.title || "").toLowerCase()}|${company.toLowerCase()}`;
          if (exclude && exclude.test(job.title || "")) { excluded++; continue; }
          if (!allowed.test(where)) { restricted++; continue; }
          const entry = seen.get(key) || {
            title: job.title, company, created: job.created, url: job.url,
            workplace: s.workplace || "any", places: new Set(), matchedQueries: new Set(),
          };
          entry.places.add(slugPlace);
          entry.matchedQueries.add(title);
          seen.set(key, entry);
        }
      } catch (e) {
        errors.push(`${title} / ${s.location || s.workplace || "any"}: ${e.message}`);
      }
      await sleep(cfg.delayMs);
    }
  }

  const rows = [...seen.values()]
    .sort((a, b) => String(b.created).localeCompare(String(a.created)))
    .map((e) => [
      (e.created || "").slice(0, 10), e.title, e.company,
      [...e.places].filter(Boolean).join(", ") || "-", e.workplace, e.url,
    ].join(" | "));

  return {
    summary: {
      queries: cfg.titles.length * cfg.searches.length,
      postingsFetched: fetched,
      keptUnique: rows.length,
      droppedLocationRestricted: restricted,
      droppedByExcludePattern: excluded,
      errors,
    },
    rows, // date | title | company | places | workplace | url
  };
}

// A full sweep takes longer than most browser tools wait (about 45 seconds), so it runs in the
// background. After a minute, read the result with a second script: window.__workableSweep
window.__workableSweep = "running";
workableSweep(CONFIG).then(
  (r) => { window.__workableSweep = r; },
  (e) => { window.__workableSweep = { error: String(e) }; },
);
"started; read window.__workableSweep in about a minute";
