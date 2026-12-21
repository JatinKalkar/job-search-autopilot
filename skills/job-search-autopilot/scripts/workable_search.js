// Workable job-board sweep: run inside a jobs.workable.com tab with the browser's
// javascript tool (it uses a same-origin fetch, so it must run on that site).
//
// It queries the board's JSON feed for every title x place, keeps postings whose location
// text matches ALLOWED (the candidate's country, "Worldwide", their region...), and returns
// one line per unique posting plus counts for the summary.
//
// The feed (/api/v1/jobs) is undocumented and may change. If it errors, fall back to the
// search page: https://jobs.workable.com/search?query=<title>&workplace=remote
//
// Edit the CONFIG block for the candidate, then paste the whole file as the script.
// The values below are an EXAMPLE (a creative professional in India who also targets the
// UAE); replace titles, searches and the allowed pattern with the profile's own.

const CONFIG = {
  titles: [
    "creative director", "creative strategist", "head of content", "content strategist",
    "content lead", "brand strategist", "brand manager", "video producer", "creative producer",
    "social media manager", "influencer marketing manager", "creative operations",
  ],
  // Each search: workplace "remote" | "hybrid" | "on_site" | "" and an optional location.
  searches: [
    { workplace: "remote", location: "" },
    { workplace: "remote", location: "India" },
    { workplace: "", location: "Mumbai" },
    { workplace: "", location: "Dubai" },
  ],
  dayRange: 7,
  // Postings are kept when their location text or URL matches this pattern.
  allowed: /india|mumbai|pune|dubai|abu dhabi|united arab emirates|uae|worldwide|anywhere|global|apac|asia/i,
  // Titles matching this are dropped as out of level or domain (edit to taste).
  exclude: /\bintern(ship)?\b|\bjunior\b|\bjr\b|\btrainee\b|\bvideo editor\b|\bmedia buyer\b/i,
  delayMs: 400, // be polite between requests
};

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function workableSweep(cfg) {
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
          const where = [
            JSON.stringify(job.location || ""), JSON.stringify(job.locations || ""), job.url || "",
          ].join(" ");
          const company = (job.company && (job.company.title || job.company.name)) || "";
          const key = `${(job.title || "").toLowerCase()}|${company.toLowerCase()}`;
          if (cfg.exclude.test(job.title || "")) { excluded++; continue; }
          if (!cfg.allowed.test(where)) { restricted++; continue; }
          const slugPlace = ((job.url || "").match(/-in-(.+?)-at-/) || [])[1] || "";
          const entry = seen.get(key) || {
            title: job.title, company, created: job.created, url: job.url,
            workplace: s.workplace || "any", places: new Set(), matchedQueries: new Set(),
          };
          entry.places.add(decodeURIComponent(slugPlace).replace(/-/g, " "));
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

await workableSweep(CONFIG);
