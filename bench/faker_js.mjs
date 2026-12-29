import { createRequire } from "node:module";
import { writeSync } from "node:fs";
const { faker: f } = createRequire(process.env.RIVALS + "/")("@faker-js/faker/locale/en");
const n = Number(process.argv[2]); f.seed(1);
const q = (s) => (/[",\n]/.test(s) ? `"${s.replaceAll('"', '""')}"` : s);
const put = (s) => { const b = Buffer.from(s); let at = 0; while (at < b.length) at += writeSync(1, b, at); };
let out = "id,name,email,company,city,created\n";
for (let i = 0; i < n; i++) {
  out += `${f.string.uuid()},${q(f.person.fullName())},${f.internet.email()},${q(f.company.name())},${q(f.location.city())},${f.date.past({ years: 2 }).toISOString()}\n`;
  if (out.length > 1 << 16) { put(out); out = ""; }
}
put(out);
