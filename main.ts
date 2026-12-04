// news-image-20261204 v3 entrypoint.
//
// Delivers the pre-rendered entry.png (drawn offline by render.py) into
// the grader's output directory. Synchronous stdlib only: the file is
// resolved relative to this module (never the process cwd), its size,
// sha256 and PNG magic are verified before the copy, and the written
// copy is re-read and re-verified so a truncated or altered artifact
// can never slip through silently. The output directory itself is
// never chmodded (the grader's /output is a root-owned 0777 mount and
// chmod on it fails with EPERM); only the file we write gets mode 0644.
import { createHash } from "node:crypto";
import { chmodSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const EXPECTED_SHA256 =
  "989ba62d139838be66d363f87c4a60581ed41c8976a7ee121bd9cca7a6117958";
const EXPECTED_BYTES = 550972;
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

function digest(buf: Buffer): string {
  return createHash("sha256").update(buf).digest("hex");
}

function verify(buf: Buffer, label: string): void {
  if (buf.length !== EXPECTED_BYTES) {
    throw new Error(`${label}: size ${buf.length} != expected ${EXPECTED_BYTES}`);
  }
  for (let i = 0; i < PNG_MAGIC.length; i++) {
    if (buf[i] !== PNG_MAGIC[i]) {
      throw new Error(`${label}: missing PNG magic at byte ${i}`);
    }
  }
  const got = digest(buf);
  if (got !== EXPECTED_SHA256) {
    throw new Error(`${label}: sha256 ${got} != expected ${EXPECTED_SHA256}`);
  }
}

function main(): void {
  const botDir =
    process.env.MAKEFUN_BOT_DIR ?? dirname(fileURLToPath(import.meta.url));
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? join(botDir, "out");
  const source = join(botDir, "entry.png");
  const target = join(outDir, "entry.png");

  const bytes = readFileSync(source);
  verify(bytes, "entry.png (source)");

  mkdirSync(outDir, { recursive: true });
  writeFileSync(target, bytes);
  chmodSync(target, 0o644);

  const written = readFileSync(target);
  verify(written, "entry.png (written)");
  console.log(
    `entry.png delivered: ${written.length} bytes, sha256 ${EXPECTED_SHA256}`,
  );
}

try {
  main();
} catch (err) {
  console.error(err instanceof Error ? err.message : String(err));
  process.exit(1);
}
