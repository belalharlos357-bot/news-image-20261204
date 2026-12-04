// news-image-20261204 entrypoint.
// Delivers the pre-rendered entry.png (drawn by render.py with PIL) into the
// grader's output directory, verifying its sha256 before and after the copy
// so a truncated or altered artifact can never slip through silently.
import { createHash } from "node:crypto";
import { mkdir, readFile, writeFile, chmod } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const EXPECTED_SHA256 =
  "9907623e55b5bc7126e6e183f3b5c3b747924cac93d7dd62d193e78eefe86ab3";
const EXPECTED_BYTES = 354651;

function digest(buf: Buffer): string {
  return createHash("sha256").update(buf).digest("hex");
}

async function main(): Promise<void> {
  const botDir = process.env.MAKEFUN_BOT_DIR ?? dirname(fileURLToPath(import.meta.url));
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? join(botDir, "out");
  const source = join(botDir, "entry.png");
  const target = join(outDir, "entry.png");

  const bytes = await readFile(source);
  if (bytes.length !== EXPECTED_BYTES) {
    throw new Error(`entry.png size ${bytes.length} != expected ${EXPECTED_BYTES}`);
  }
  const before = digest(bytes);
  if (before !== EXPECTED_SHA256) {
    throw new Error(`entry.png sha256 ${before} != expected ${EXPECTED_SHA256}`);
  }
  // JPEG magic: the gate reads the format from the first bytes.
  if (bytes[0] !== 0xff || bytes[1] !== 0xd8 || bytes[2] !== 0xff) {
    throw new Error("entry.png does not start with JPEG magic bytes");
  }

  // The grader's /output is a root-owned mount (mode 0777): creating it is
  // a no-op when it exists, but chmod on it would fail with EPERM for the
  // program's user, so only the file we write gets its mode set.
  await mkdir(outDir, { recursive: true });
  await writeFile(target, bytes);
  await chmod(target, 0o644);

  const written = await readFile(target);
  if (digest(written) !== EXPECTED_SHA256) {
    throw new Error("written entry.png failed post-copy sha256 check");
  }
  console.log(`entry.png delivered: ${written.length} bytes, sha256 ${EXPECTED_SHA256}`);
}

main().catch((err) => {
  console.error(err instanceof Error ? err.message : String(err));
  process.exit(1);
});
