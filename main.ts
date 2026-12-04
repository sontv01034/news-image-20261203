import { copyFileSync, mkdirSync, readFileSync } from "node:fs";

const out = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(out, { recursive: true });
// Refuse to hand in a non-PNG: the gate reads the first bytes.
const bytes = readFileSync("entry.png");
if (bytes[0] !== 0x89 || bytes[1] !== 0x50 || bytes[2] !== 0x4e || bytes[3] !== 0x47) {
  throw new Error("entry.png is not a PNG");
}
copyFileSync("entry.png", `${out}/entry.png`);
