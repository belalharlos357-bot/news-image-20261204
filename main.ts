// news-image-20261204 v4 entrypoint.
//
// Hands the pre-rendered entry.png (drawn offline by render.py) to the
// grader's output directory. Everything is synchronous Node stdlib:
// the source file is located from this module's own directory (never
// the process cwd), checked for exact size, PNG magic and sha256
// before copying, then the written copy is read back and checked
// again so a damaged artifact fails loudly instead of scoring badly.
// The output directory is never chmodded: in the grader it is a
// root-owned 0777 mount and chmod from uid 65534 raises EPERM (the
// v1 round-1 rejection). Only the file we create gets mode 0644.
import { createHash } from "node:crypto";
import { chmodSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_SHA256 =
  "6f77ddd67bb803c3698922a33d3776eeacf8b300df753e1c95b4b954a160510b";
const PNG_BYTES = 581804;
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
