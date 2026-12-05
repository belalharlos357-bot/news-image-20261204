// news-image-20261204 v5 entrypoint.
//
// Delivers the pre-rendered entry.png (drawn offline by render.py)
// to the grader output directory. Pure synchronous Node stdlib: the
// artifact is located from this module's own directory (never the
// process cwd), verified for exact size, PNG magic and sha256, then
// the written copy is read back and verified again so a damaged
// artifact fails loudly instead of scoring badly. The output
// directory itself is never chmodded: in the grader it is a
// root-owned 0777 mount and chmod from uid 65534 raises EPERM (the
// v1 round-1 rejection). Only the file we create gets mode 0644.
import { createHash } from "node:crypto";
import { chmodSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_SHA256 =
  "a3852785842c37c8d48de5ac3265007c0448017b497908c6d1e3e26c86c26c13";
const PNG_BYTES = 517376;
const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

function sha256Hex(data: Buffer): string {
  return createHash("sha256").update(data).digest("hex");
}

function assertArtifact(data: Buffer, where: string): void {
  if (data.length !== PNG_BYTES) {
    throw new Error(`${where}: expected ${PNG_BYTES} bytes, got ${data.length}`);
  }
  for (let i = 0; i < PNG_SIGNATURE.length; i++) {
    if (data[i] !== PNG_SIGNATURE[i]) {
      throw new Error(`${where}: PNG signature mismatch at byte ${i}`);
    }
  }
  const actual = sha256Hex(data);
  if (actual !== PNG_SHA256) {
    throw new Error(`${where}: sha256 ${actual} != pinned ${PNG_SHA256}`);
  }
}

function deliver(): void {
  const botDir =
    process.env.MAKEFUN_BOT_DIR ?? dirname(fileURLToPath(import.meta.url));
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? join(botDir, "out");
  const sourcePath = join(botDir, "entry.png");
  const targetPath = join(outDir, "entry.png");

  const payload = readFileSync(sourcePath);
  assertArtifact(payload, "entry.png (source)");

  mkdirSync(outDir, { recursive: true });
  writeFileSync(targetPath, payload);
  chmodSync(targetPath, 0o644);

  const landed = readFileSync(targetPath);
  assertArtifact(landed, "entry.png (written)");
  console.log(
    `entry.png delivered: ${landed.length} bytes, sha256 ${PNG_SHA256}`,
  );
}

try {
  deliver();
} catch (err) {
  console.error(err instanceof Error ? err.message : String(err));
  process.exit(1);
}
