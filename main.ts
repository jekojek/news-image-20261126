// The World in One Day - 26 November 2026.
// Entry program (Node 22, standard library only, no network): place the
// pre-rendered entry.png that sits beside this file into the output
// directory the grader provides, then confirm the copy is byte-identical.
// The program is deterministic: two runs write the same bytes.
import { copyFileSync, readFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const from = join(import.meta.dirname, "entry.png");
const to = join(outDir, "entry.png");
copyFileSync(from, to);
const same = readFileSync(from).equals(readFileSync(to));
if (!same) {
  console.error("entry.png did not copy cleanly");
  process.exit(1);
}
console.log(`entry.png written to ${to}`);
