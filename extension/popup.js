import {
  CANON_TYPES, nextCanon, skipCount, progress, showState,
  withLast, withTypes, parseEp, normaliseImport,
} from "./core.js";

const api = globalThis.browser ?? globalThis.chrome;
const $ = (id) => document.getElementById(id);

async function loadJSON(path) {
  const r = await fetch(path);
  if (!r.ok) throw new Error(`${path}: HTTP ${r.status}`);
  return r.json();
}

let eps = [];
let slug = null;
let state = { progress: {}, lastShow: null };
const save = () => api.storage.local.set(state);

async function init() {
  let index = [];
  try { index = await loadJSON("data/index.json"); } catch { /* shown as "no shows" below */ }
  const stored = await api.storage.local.get(["progress", "lastShow"]);
  state = { progress: stored.progress ?? {}, lastShow: stored.lastShow ?? null };

  buildTypeBoxes();
  wireBackup();
  if (!index.length) {
    $("empty").hidden = false;
    $("showWrap").hidden = $("main").hidden = true;
    return;
  }
  const sel = $("show");
  for (const s of index) sel.add(new Option(s.title, s.slug));
  sel.addEventListener("change", () => pick(sel.value));
  const start = index.some((s) => s.slug === state.lastShow) ? state.lastShow : index[0].slug;
  sel.value = start;
  await pick(start);
}

async function pick(s) {
  slug = s;
  state.lastShow = s;
  await save();
  try {
    eps = (await loadJSON(`data/shows/${s}.json`)).eps;
  } catch {
    eps = [];
    $("next").textContent = "Couldn't load this show's data. Rebuild the data files and reload the extension.";
    for (const id of ["skip", "stats"]) $(id).textContent = "";
    $("done").disabled = true;
    $("setLast").disabled = true;
    return;
  }
  $("setLast").disabled = false;
  render();
}

function buildTypeBoxes() {
  for (const [key, label] of Object.entries(CANON_TYPES)) {
    const l = document.createElement("label");
    const c = document.createElement("input");
    c.type = "checkbox";
    c.dataset.type = key;
    c.addEventListener("change", async () => {
      const types = [...document.querySelectorAll("[data-type]")].filter((x) => x.checked).map((x) => x.dataset.type);
      state.progress = withTypes(state.progress, slug, types);
      await save();
      render();
    });
    l.append(c, " " + label);
    $("types").append(l);
  }
}

function render() {
  const st = showState(state.progress, slug);
  const next = nextCanon(eps, st.last, st.types);
  const p = progress(eps, st.last, st.types);

  if (st.types.length === 0) {
    $("next").textContent = "Tick at least one episode type below.";
    $("skip").textContent = "";
    $("done").textContent = "Nothing to track";
    $("done").disabled = true;
  } else if (next) {
    $("next").textContent = `Next canon: Ep ${next.n}` + (next.title ? ` — ${next.title}` : "");
    const k = skipCount(eps, st.last, next);
    $("skip").textContent = k ? `Skip ${k} non-canon episode${k > 1 ? "s" : ""} (${st.last + 1}–${next.n - 1})` : "";
    $("done").textContent = `I watched Ep ${next.n} ✓`;
    $("done").disabled = false;
  } else {
    $("next").textContent = "No more canon episodes. You're caught up!";
    $("skip").textContent = "";
    $("done").textContent = "Nothing left to watch";
    $("done").disabled = true;
  }
  $("bar").max = Math.max(p.total, 1);
  $("bar").value = p.done;
  $("stats").textContent = `Canon watched: ${p.done} / ${p.total}`;
  $("last").value = st.last;
  document.querySelectorAll("[data-type]").forEach((c) => (c.checked = st.types.includes(c.dataset.type)));

  $("done").onclick = async () => {
    if (!next) return;
    state.progress = withLast(state.progress, slug, next.n);
    await save();
    render();
  };
  $("setLast").onclick = async () => {
    const n = parseEp($("last").value);
    if (n === null) return;
    state.progress = withLast(state.progress, slug, n);
    await save();
    render();
  };
}

function wireBackup() {
  $("export").onclick = async () => {
    const text = JSON.stringify({ progress: state.progress }, null, 1);
    $("backup").value = text;
    try { await navigator.clipboard.writeText(text); $("backupMsg").textContent = "Copied to clipboard."; }
    catch { $("backupMsg").textContent = "Copy it from the box above."; }
  };
  $("import").onclick = async () => {
    const imported = normaliseImport($("backup").value);
    if (!imported) { $("backupMsg").textContent = "That doesn't look like a valid backup."; return; }
    state.progress = { ...state.progress, ...imported };
    await save();
    $("backupMsg").textContent = `Imported ${Object.keys(imported).length} show(s).`;
    if (slug && eps.length) render();
  };
}

init();
