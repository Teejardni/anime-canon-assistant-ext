// Pure logic, no browser APIs, so it can be unit-tested with node.
export const CANON_TYPES = {
  canon: "Canon",
  mixed: "Mixed canon/filler",
};
export const DEFAULT_TYPES = Object.keys(CANON_TYPES);

const LEGACY_TYPES = { manga: "canon", anime: "canon" };
const cleanTypes = (arr) => [...new Set(
  arr.map((t) => LEGACY_TYPES[t] ?? t).filter((t) => t in CANON_TYPES)
)];

const isCanon = (ep, types) => types.includes(ep.t);

/** First canon episode after `last`, or null. */
export function nextCanon(eps, last, types) {
  return eps.find((e) => e.n > last && isCanon(e, types)) ?? null;
}

/** How many episodes sit between `last` and `next` (the ones to skip). */
export function skipCount(eps, last, next) {
  if (!next) return 0;
  return eps.filter((e) => e.n > last && e.n < next.n).length;
}

export function progress(eps, last, types) {
  const canon = eps.filter((e) => isCanon(e, types));
  return { total: canon.length, done: canon.filter((e) => e.n <= last).length };
}

export function parseEp(value) {
  if (value === null || value === undefined || String(value).trim() === "") return null;
  const n = Number(value);
  return Number.isInteger(n) && n >= 0 ? n : null;
}

export function showState(progressMap, slug) {
  const s = progressMap?.[slug] ?? {};
  return {
    last: parseEp(s.last) ?? 0,
    types: Array.isArray(s.types) ? cleanTypes(s.types) : [...DEFAULT_TYPES],
  };
}

export const withLast = (progressMap, slug, last) => ({
  ...progressMap,
  [slug]: { ...showState(progressMap, slug), last },
});

export const withTypes = (progressMap, slug, types) => ({
  ...progressMap,
  [slug]: { ...showState(progressMap, slug), types },
});

/** Validate pasted backup JSON; returns a clean progress map or null. */
export function normaliseImport(text) {
  let data;
  try { data = JSON.parse(text); } catch { return null; }
  const src = data?.progress;
  if (!src || typeof src !== "object" || Array.isArray(src)) return null;
  const out = {};
  for (const [slug, v] of Object.entries(src)) {
    if (!/^[a-z0-9-]+$/.test(slug)) continue;
    out[slug] = showState({ [slug]: v }, slug);
  }
  return out;
}
