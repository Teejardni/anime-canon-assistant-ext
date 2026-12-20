import test from "node:test";
import assert from "node:assert/strict";
import {
  nextCanon, skipCount, progress, parseEp, showState, withLast, withTypes, normaliseImport, DEFAULT_TYPES,
} from "../extension/core.js";

const eps = [
  { n: 1, t: "canon" }, { n: 2, t: "filler" }, { n: 3, t: "filler" },
  { n: 4, t: "mixed" }, { n: 5, t: "canon" }, { n: 6, t: "filler" },
];

test("next canon skips filler, counts mixed by default", () => {
  assert.equal(nextCanon(eps, 1, DEFAULT_TYPES).n, 4);
  assert.equal(nextCanon(eps, 0, DEFAULT_TYPES).n, 1);
  assert.equal(nextCanon(eps, 5, DEFAULT_TYPES), null);
});
test("respects canon type choice", () => {
  assert.equal(nextCanon(eps, 1, ["canon"]).n, 5);
  assert.equal(nextCanon(eps, 1, ["mixed"]).n, 4);
  assert.equal(nextCanon(eps, 0, []), null);
});
test("skip count", () => {
  assert.equal(skipCount(eps, 1, nextCanon(eps, 1, DEFAULT_TYPES)), 2);
  assert.equal(skipCount(eps, 0, nextCanon(eps, 0, DEFAULT_TYPES)), 0);
  assert.equal(skipCount(eps, 5, null), 0);
});
test("progress", () => {
  assert.deepEqual(progress(eps, 4, DEFAULT_TYPES), { total: 3, done: 2 });
  assert.deepEqual(progress(eps, 4, ["canon"]), { total: 2, done: 1 });
});
test("parseEp", () => {
  assert.equal(parseEp("12"), 12);
  assert.equal(parseEp("0"), 0);
  for (const bad of ["", "  ", "-1", "1.5", "abc", null, undefined]) assert.equal(parseEp(bad), null);
});
test("state helpers are immutable and default sensibly", () => {
  const a = {};
  const b = withLast(a, "x", 7);
  assert.deepEqual(a, {});
  assert.equal(showState(b, "x").last, 7);
  assert.deepEqual(showState(b, "x").types, DEFAULT_TYPES);
  assert.deepEqual(showState(withTypes(b, "x", ["canon"]), "x"), { last: 7, types: ["canon"] });
  assert.deepEqual(showState(withTypes(b, "x", []), "x").types, []);
  assert.deepEqual(showState({}, "y"), { last: 0, types: DEFAULT_TYPES });
});
test("settings saved by earlier builds migrate", () => {
  assert.deepEqual(showState({ x: { last: 3, types: ["manga", "mixed", "anime"] } }, "x"), { last: 3, types: ["canon", "mixed"] });
});
test("import validates and cleans", () => {
  assert.equal(normaliseImport("not json"), null);
  assert.equal(normaliseImport('{"progress":[1]}'), null);
  const out = normaliseImport('{"progress":{"one-piece":{"last":"5","types":["manga","bogus"]},"BAD slug":{"last":1}}}');
  assert.deepEqual(out, { "one-piece": { last: 5, types: ["canon"] } });
});
