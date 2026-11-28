import { AbsoluteFill, Img, staticFile } from "remotion";
import { CREAM, CRIMSON, elite, INK } from "./graphics";

// Channel art for Dangerously Yours, in the ink-noir house style (dangerously-yours.md).

// YouTube banner: 2560x1440. Every device shows the middle 1546x423 ("safe area"), desktop shows
// the full-width 2560x423 band, TVs the whole image. All text stays inside the safe area.
const SAFE = { x: (2560 - 1546) / 2, y: (1440 - 423) / 2, w: 1546, h: 423 };
const BAND = { y: (1440 - 423) / 2, h: 423 };

const Panel: React.FC<{ src: string; x: number; y: number; w: number; h: number; rot: number; pos?: string }> = ({ src, x, y, w, h, rot, pos }) => (
  <div
    style={{
      position: "absolute",
      left: x,
      top: y,
      width: w,
      height: h,
      rotate: `${rot}deg`,
      border: `10px solid ${INK}`,
      outline: `5px solid ${CREAM}`,
      boxShadow: "18px 22px 0 rgba(0,0,0,0.6)",
      overflow: "hidden",
    }}
  >
    <Img src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: pos ?? "50% 50%" }} />
  </div>
);

const Halftone: React.FC<{ light?: boolean }> = ({ light }) => (
  <AbsoluteFill
    style={{
      opacity: light ? 0.1 : 0.18,
      mixBlendMode: light ? "screen" : "multiply",
      backgroundImage: `radial-gradient(circle, ${light ? "#fff" : "#000"} 1.6px, transparent 2px)`,
      backgroundSize: "9px 9px",
    }}
  />
);

export const ChannelBanner: React.FC = () => (
  <AbsoluteFill style={{ background: INK }}>
    <Halftone light />
    {/* TV-only area above and below the band: the blizzard, faint */}
    <AbsoluteFill style={{ opacity: 0.22 }}>
      <Img src={staticFile("dangerously-yours-ep1/img/E4.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
    </AbsoluteFill>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(11,11,11,0.55) 30%, rgba(11,11,11,0.95) 75%)" }} />
    {/* desktop band: two comic panels either side of the title */}
    {/* panels sit entirely outside the safe area (x < 507 and x > 2053), so phones never crowd the title */}
    <Panel src="dangerously-yours-ep1/img/E1.jpg" x={45} y={BAND.y + 45} w={430} h={330} rot={-2} pos="50% 40%" />
    <Panel src="dangerously-yours-ep1/img/N32.png" x={2560 - 45 - 430} y={BAND.y + 45} w={430} h={330} rot={2} pos="50% 45%" />
    {/* safe area: title */}
    <div
      style={{
        position: "absolute",
        left: SAFE.x,
        top: SAFE.y,
        width: SAFE.w,
        height: SAFE.h,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        textAlign: "center",
      }}
    >
      <div style={{ fontFamily: elite, fontSize: 40, letterSpacing: 14, color: CRIMSON }}>WHAT IF YOUR CRUSH WAS…</div>
      <div
        style={{
          fontFamily: elite,
          fontSize: 128,
          lineHeight: 1.05,
          color: CREAM,
          WebkitTextStroke: `10px ${INK}`,
          paintOrder: "stroke fill",
          textShadow: `8px 8px 0 ${INK}`,
          margin: "18px 0 22px",
          whiteSpace: "nowrap",
        }}
      >
        DANGEROUSLY YOURS
      </div>
      <div style={{ width: 760, height: 6, background: CRIMSON, marginBottom: 26 }} />
      <div style={{ fontFamily: elite, fontSize: 40, color: CREAM, letterSpacing: 3 }}>spicy supernatural stories · new every week</div>
    </div>
    <Halftone />
  </AbsoluteFill>
);

// Video watermark (YouTube "branding" watermark, 150x150): the crimson bitten heart in ink.
export const Watermark: React.FC = () => (
  <AbsoluteFill style={{ background: INK, alignItems: "center", justifyContent: "center", overflow: "hidden" }}>
    <Img src={staticFile("dangerously-yours-branding/profile-800.png")} style={{ width: "112%", height: "112%", objectFit: "cover" }} />
  </AbsoluteFill>
);

// Profile picture (800x800, YouTube shows it as a circle): the ink-noir bitten heart.
// The generated art is 16:9 with a grey glow and its own thin cream ring (radius about 318 px,
// centred near (630, 355)). Scaled 1.1x, that ring becomes the logo's frame; everything
// outside it is masked to pure ink black.
const AV_SCALE = 1.1;
export const Avatar: React.FC = () => (
  <AbsoluteFill style={{ background: INK }}>
    <Img
      src={staticFile("dangerously-yours-branding/avatar-ink-raw.png")}
      style={{ position: "absolute", width: 1280 * AV_SCALE, height: 720 * AV_SCALE, left: 400 - 630 * AV_SCALE, top: 400 - 355 * AV_SCALE }}
    />
    <AbsoluteFill style={{ background: `radial-gradient(circle 400px at 50% 50%, rgba(11,11,11,0) 360px, ${INK} 378px)` }} />
  </AbsoluteFill>
);
