import { loadFont } from "@remotion/google-fonts/SpecialElite";
import { AbsoluteFill, Easing, Img, interpolate, Sequence, useCurrentFrame, useVideoConfig } from "remotion";
import { asset, PAGES, rand, SHOTS, ShotId, SoundDesign, TimeOffset, useSeconds } from "./shared";

// STYLE 3: Ink-noir motion comic.
// Black-and-white ink panels with halftone and one crimson accent. Each shot
// slams onto the page as a new panel (with an impact shake), earlier panels stay
// underneath and darken, so a comic page builds up. Narration is typed into
// cream caption boxes in sync with the voice.

const { fontFamily } = loadFont("normal", { weights: ["400"], subsets: ["latin"] });

const IMAGES: Record<ShotId, string> = {
  inn: "ink/s1-inn.jpg",
  pass: "ink/s2-pass.jpg",
  desk: "ink/s3-desk.jpg",
  wide: "ink/s4-wide.jpg",
  keys: "ink/s5-keys.jpg",
  silas: "ink/s6-silas.jpg",
};

type Layout = { x: number; y: number; w: number; h: number; rot: number; boxSide: "left" | "right" };
const LAYOUT: Record<ShotId, Layout> = {
  inn: { x: 60, y: 50, w: 1800, h: 980, rot: 0, boxSide: "left" },
  pass: { x: 210, y: 100, w: 1540, h: 860, rot: -2.5, boxSide: "right" },
  desk: { x: 110, y: 70, w: 1700, h: 940, rot: 1.6, boxSide: "left" },
  wide: { x: 40, y: 250, w: 1840, h: 580, rot: 0, boxSide: "left" },
  keys: { x: 380, y: 60, w: 1160, h: 960, rot: -1.5, boxSide: "right" },
  silas: { x: 80, y: 55, w: 1760, h: 970, rot: 0.8, boxSide: "left" },
};

const SLAM = 0.2; // seconds for a panel to land

export const InkNoirComic: React.FC = () => {
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0b0b" }}>
      <Shake>
        {SHOTS.map((shot, i) => {
          const from = Math.round(Math.max(0, shot.start - (i === 0 ? 0 : 0.08)) * fps);
          return (
            <Sequence key={shot.id} name={`Panel ${i + 1}: ${shot.id}`} from={from}>
              <TimeOffset.Provider value={from / fps}>
                <Panel index={i} id={shot.id} />
              </TimeOffset.Provider>
            </Sequence>
          );
        })}
      </Shake>
      <Halftone />
      <SoundDesign transitionSfx="panel-slam.mp3" transitionVolume={0.42} />
    </AbsoluteFill>
  );
};

// A short jolt whenever a panel lands.
const Shake: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const t = useSeconds();
  let dx = 0;
  let dy = 0;
  SHOTS.slice(1).forEach((s, k) => {
    const since = t - (s.start + SLAM - 0.08);
    if (since >= 0 && since < 0.22) {
      const amp = (1 - since / 0.22) * 14;
      dx += (rand(Math.floor(t * 60) + k) - 0.5) * 2 * amp;
      dy += (rand(Math.floor(t * 60) * 3 + k) - 0.5) * 2 * amp;
    }
  });
  return <AbsoluteFill style={{ translate: `${dx}px ${dy}px` }}>{children}</AbsoluteFill>;
};

const Panel: React.FC<{ index: number; id: ShotId }> = ({ index, id }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = useSeconds();
  const L = LAYOUT[id];
  const shot = SHOTS[index];
  const next = SHOTS[index + 1];
  const land = interpolate(frame, [0, SLAM * fps], [0, 1], {
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.6, 0, 0.9, 0.6),
  });
  // once the next panel lands on top, this one sinks into the page
  const buried = next ? interpolate(t, [next.start, next.start + 0.4], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 0;
  const push = interpolate(t, [shot.start, shot.end + 0.6], [1.03, 1.13], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const flash = index === 0 ? 0 : interpolate(frame, [SLAM * fps, SLAM * fps + 3], [0.85, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const exterior = id === "inn" || id === "pass" || id === "wide";
  // Only keep the two panels under the current one; older ones are fully covered.
  const current = SHOTS.findIndex((s) => t >= s.start && t < s.end);
  if (current - index > 2) return null;
  return (
    <AbsoluteFill>
      <div
        style={{
          position: "absolute",
          left: L.x,
          top: L.y,
          width: L.w,
          height: L.h,
          rotate: `${L.rot + (1 - land) * (index % 2 ? 6 : -6)}deg`,
          scale: String(index === 0 ? interpolate(frame, [0, 0.8 * fps], [1.06, 1], { extrapolateRight: "clamp" }) : 1 + (1 - land) * 0.35),
          opacity: index === 0 ? interpolate(frame, [0, 0.35 * fps], [0, 1], { extrapolateRight: "clamp" }) : land > 0 ? 1 : 0,
          border: "10px solid #0b0b0b",
          outline: "5px solid #efe8d8",
          boxShadow: "18px 22px 0 rgba(0,0,0,0.6)",
          overflow: "hidden",
          background: "#111",
        }}
      >
        <AbsoluteFill style={{ scale: String(push) }}>
          <Img src={asset(IMAGES[id])} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
          {id === "silas" ? <RoomNine /> : null}
        </AbsoluteFill>
        {exterior ? <SnowStreaks seed={index * 11} /> : null}
        {id === "silas" ? <CrimsonPulse /> : null}
        <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
        <AbsoluteFill style={{ background: "#000", opacity: buried * 0.65 }} />
        <NarrationBox page={index} side={L.boxSide} />
      </div>
    </AbsoluteFill>
  );
};

// Wind-driven snow drawn as short white ink strokes.
const SnowStreaks: React.FC<{ seed: number }> = ({ seed }) => {
  const t = useSeconds();
  return (
    <svg viewBox="0 0 1920 1080" preserveAspectRatio="none" style={{ position: "absolute", inset: 0, width: "100%", height: "100%" }}>
      {new Array(140).fill(0).map((_, i) => {
        const speed = 380 + rand(seed + i) * 420;
        const len = 14 + rand(i * 7 + seed) * 26;
        const y = ((rand(seed * 3 + i * 13) * 1200 + t * speed) % 1200) - 60;
        const x = ((rand(seed + i * 29) * 2300 + t * speed * 0.6) % 2300) - 200;
        return <line key={i} x1={x} y1={y} x2={x + len * 0.6} y2={y + len} stroke="#f4f4f4" strokeWidth={2 + rand(i) * 2.5} strokeLinecap="round" opacity={0.8} />;
      })}
    </svg>
  );
};

// The generated door plate reads "7"; cover it with a crimson "9" plate.
const RoomNine: React.FC = () => (
  <div
    style={{
      position: "absolute",
      left: "70.2%",
      top: "21.5%",
      width: "4.6%",
      height: "10.5%",
      background: "#b3121d",
      border: "4px solid #0b0b0b",
      borderRadius: 6,
      display: "flex",
      alignItems: "center",
      justifyContent: "center",
      fontFamily,
      fontSize: 64,
      fontWeight: 700,
      color: "#f1e8d2",
      rotate: "2deg",
    }}
  >
    9
  </div>
);

// A crimson ink bleed at the edges as Silas is named.
const CrimsonPulse: React.FC = () => {
  const t = useSeconds();
  const p = interpolate(t, [15.4, 16.0, 16.5], [0, 1, 0.8], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill
      style={{
        background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 45%, rgba(150,10,20,0.75) 100%)",
        opacity: p,
        mixBlendMode: "multiply",
      }}
    />
  );
};

// Cream caption box; each word is typed letter by letter while it is spoken.
const NarrationBox: React.FC<{ page: number; side: "left" | "right" }> = ({ page, side }) => {
  const t = useSeconds();
  const words = PAGES[page];
  if (t < words[0].start - 0.05) return null;
  return (
    <div
      style={{
        position: "absolute",
        top: 34,
        [side]: 34,
        maxWidth: 820,
        background: "#f1e8d2",
        border: "5px solid #0b0b0b",
        boxShadow: "8px 8px 0 #0b0b0b",
        padding: "16px 24px 14px",
        fontFamily,
        fontSize: 46,
        lineHeight: 1.22,
        color: "#111",
        rotate: side === "left" ? "-1deg" : "1deg",
      }}
    >
      {words.map((w, i) => {
        if (t < w.start - 0.03) return null;
        const chars = Math.ceil(
          interpolate(t, [w.start - 0.03, Math.max(w.start + 0.05, w.end - 0.05)], [0, w.text.length], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          }),
        );
        return (
          <span key={i} style={{ color: w.accent ? "#b3121d" : undefined, fontWeight: w.accent ? 700 : 400 }}>
            {w.text.slice(0, chars)}
            {i < words.length - 1 ? " " : ""}
          </span>
        );
      })}
    </div>
  );
};

const Halftone: React.FC = () => (
  <AbsoluteFill
    style={{
      pointerEvents: "none",
      opacity: 0.18,
      mixBlendMode: "multiply",
      backgroundImage: "radial-gradient(circle, #000 1.6px, transparent 2px)",
      backgroundSize: "9px 9px",
    }}
  />
);
