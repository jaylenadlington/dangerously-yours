// Render stills of a composition at given times (seconds) with one bundle, then tile them.
// usage: node dangerously-yours-tools/check-frames.mjs <compositionId> <outDir> <t1,t2,...> [scale]
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "node:path";
import fs from "node:fs";

const [id, outDir, times, scaleArg] = process.argv.slice(2);
const scale = Number(scaleArg ?? 0.4);
fs.mkdirSync(outDir, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
const browserExecutable = "/opt/pw-browsers/chromium";
const comp = await selectComposition({ serveUrl, id, browserExecutable, chromeMode: "chrome-for-testing" });
for (const t of times.split(",").map(Number)) {
  const frame = Math.min(comp.durationInFrames - 1, Math.round(t * comp.fps));
  const output = path.join(outDir, `f${String(t).padStart(7, "0")}.png`);
  await renderStill({ composition: comp, serveUrl, frame, output, scale, browserExecutable, chromeMode: "chrome-for-testing" });
  process.stdout.write(`${t} `);
}
console.log("done");
