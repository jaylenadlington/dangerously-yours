import { loadFont } from "@remotion/google-fonts/CormorantGaramond";
import { AbsoluteFill, Easing, Img, interpolate, Sequence, useCurrentFrame, useVideoConfig } from "remotion";
import { asset, PAGES, rand, SHOTS, ShotId, SoundDesign, useSeconds, TimeOffset } from "./shared";

// STYLE 1: Painted gothic storybook.
// Painted gouache stills, slow drifting camera, layered snow, candle flicker,
// soft cross-dissolves, paper grain, and an elegant italic serif caption that
// lights up word by word.

const { fontFamily } = loadFont("italic", { weights: ["500", "600"], subsets: ["latin"] });

const IMAGES: Record<ShotId, string> = {
  inn: "painted/s1-inn.jpg",
  pass: "painted/s2-pass.jpg",
  desk: "painted/s3-desk.jpg",
  wide: "painted/s4-wide.jpg",
  keys: "painted/s5-keys.jpg",
  silas: "painted/s6-silas.jpg",
};

// Camera move per shot: start/end scale and drift (percent of frame).
const MOVES: Record<ShotId, { s: [number, number]; x: [number, number]; y: [number, number] }> = {
  inn: { s: [1.18, 1.06], x: [0, 0], y: [2, 0] }, // slow pull back, revealing the inn
  pass: { s: [1.05, 1.16], x: [-1.5, 1.5], y: [0, -1] }, // creep toward the barrier
  desk: { s: [1.08, 1.16], x: [1.5, -1], y: [0, 0] }, // drift toward her
  wide: { s: [1.3, 1.02], x: [0, 0], y: [-2, 0] }, // big pull back: isolation
  keys: { s: [1.04, 1.2], x: [0, 0], y: [0, 2] }, // push in on the empty hook
  silas: { s: [1.1, 1.24], x: [-3, -6], y: [0, 0] }, // push toward the figure on the stairs
};

const FADE = 0.45; // seconds of cross-dissolve

export const PaintedStorybook: React.FC = () => {
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0f1a" }}>
      {SHOTS.map((shot, i) => (
        <Sequence
          key={shot.id}
          name={`Shot ${i + 1}: ${shot.id}`}
          from={Math.round(Math.max(0, shot.start - (i === 0 ? 0 : FADE)) * fps)}
          durationInFrames={Math.round((shot.end - shot.start + (i === 0 ? 0 : FADE) + 0.05) * fps)}
        >
          <TimeOffset.Provider value={Math.round(Math.max(0, shot.start - (i === 0 ? 0 : FADE)) * fps) / fps}>
            <PaintedShot id={shot.id} fadeIn={i !== 0} />
          </TimeOffset.Provider>
        </Sequence>
      ))}
      <PaperGrain />
      <Vignette />
      <PaintedCaptions />
      <SoundDesign transitionSfx="brush-whoosh.mp3" transitionVolume={0.22} />
    </AbsoluteFill>
  );
};

const PaintedShot: React.FC<{ id: ShotId; fadeIn: boolean }> = ({ id, fadeIn }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const m = MOVES[id];
  const p = interpolate(frame, [0, durationInFrames], [0, 1], {
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.33, 0, 0.67, 1),
  });
  const exterior = id === "inn" || id === "pass" || id === "wide";
  const warmInterior = id === "desk" || id === "keys" || id === "silas";
  return (
    <AbsoluteFill
      style={{
        opacity: fadeIn
          ? interpolate(frame, [0, FADE * fps], [0, 1], { extrapolateRight: "clamp" })
          : interpolate(frame, [0, 0.6 * fps], [0, 1], { extrapolateRight: "clamp" }),
      }}
    >
      <AbsoluteFill style={{ overflow: "hidden" }}>
        <AbsoluteFill
          style={{
            scale: String(interpolate(p, [0, 1], m.s)),
            translate: `${interpolate(p, [0, 1], m.x)}% ${interpolate(p, [0, 1], m.y)}%`,
          }}
        >
          <Img src={asset(IMAGES[id])} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
          {id === "keys" ? <EmptyHookGlow /> : null}
        </AbsoluteFill>
      </AbsoluteFill>
      {warmInterior ? <CandleFlicker strong={id === "silas"} /> : null}
      {exterior ? <Snow seed={id.length * 7} heavy={id !== "wide"} /> : null}
      {id === "silas" ? <ColdBreath /> : null}
    </AbsoluteFill>
  );
};

// Two depth layers of snow: small sharp flakes far away, big soft flakes up close.
const Snow: React.FC<{ seed: number; heavy: boolean }> = ({ seed, heavy }) => {
  const t = useSeconds();
  const count = heavy ? 160 : 110;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {new Array(count).fill(0).map((_, i) => {
        const near = i % 5 === 0;
        const size = near ? 7 + rand(seed + i) * 7 : 2 + rand(seed + i * 3) * 3;
        const speed = near ? 260 + rand(i + 11) * 120 : 70 + rand(i + 5) * 70; // px per second
        const x0 = rand(seed * 31 + i) * 2050 - 60;
        const y = ((rand(seed + i * 17) * 1200 + t * speed) % 1200) - 60;
        const sway = Math.sin(t * (0.8 + rand(i) * 1.2) + i) * (near ? 40 : 14) + t * (near ? 60 : 25);
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: (x0 + sway) % 2000,
              top: y,
              width: size,
              height: size,
              borderRadius: "50%",
              background: "rgba(235,240,250,0.9)",
              filter: near ? "blur(3px)" : "blur(0.6px)",
              opacity: near ? 0.55 : 0.75,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

// Irregular amber flicker, like a candle or old lamp breathing.
const CandleFlicker: React.FC<{ strong: boolean }> = ({ strong }) => {
  const t = useSeconds();
  const flicker = 0.5 + 0.25 * Math.sin(t * 9.1) + 0.15 * Math.sin(t * 23.7 + 1) + 0.1 * Math.sin(t * 3.3);
  return (
    <AbsoluteFill
      style={{
        mixBlendMode: "soft-light",
        background: `radial-gradient(ellipse at ${strong ? "35% 45%" : "80% 40%"}, rgba(255,170,60,${(strong ? 0.35 : 0.5) * flicker}) 0%, rgba(255,140,40,0) 55%)`,
      }}
    />
  );
};

// A faint cold mist drifting across the hallway as he appears.
const ColdBreath: React.FC = () => {
  const t = useSeconds();
  return (
    <AbsoluteFill
      style={{
        background: "radial-gradient(ellipse at 80% 55%, rgba(170,200,255,0.22), rgba(0,0,0,0) 45%)",
        opacity: interpolate(t, [14.4, 15.6], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
        translate: `${interpolate(t, [14.2, 16.5], [40, -40])}px 0px`,
      }}
    />
  );
};

// Light the one empty hook (middle row, centre) so the viewer's eye lands on it.
const EmptyHookGlow: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pulse = 0.6 + 0.4 * Math.sin((frame / fps) * 5);
  return (
    <AbsoluteFill>
      <div
        style={{
          position: "absolute",
          left: "45.5%",
          top: "31%",
          width: "8.2%",
          height: "22%",
          borderRadius: 26,
          boxShadow: `0 0 70px 26px rgba(190,30,30,${0.35 * pulse})`,
          border: `3px solid rgba(220,60,50,${0.55 * pulse})`,
          opacity: interpolate(frame, [0.5 * fps, 1.1 * fps], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
        }}
      />
    </AbsoluteFill>
  );
};

const PaperGrain: React.FC = () => (
  <AbsoluteFill style={{ mixBlendMode: "multiply", opacity: 0.35, pointerEvents: "none" }}>
    <svg width="100%" height="100%">
      <filter id="paper">
        <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="4" />
        <feColorMatrix type="saturate" values="0" />
        <feComponentTransfer>
          <feFuncA type="linear" slope="0.6" />
        </feComponentTransfer>
      </filter>
      <rect width="100%" height="100%" filter="url(#paper)" />
    </svg>
  </AbsoluteFill>
);

const Vignette: React.FC = () => (
  <AbsoluteFill
    style={{
      background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(5,7,15,0.75) 100%)",
      pointerEvents: "none",
    }}
  />
);

// Italic serif caption on a soft shadow band; words brighten as they are spoken.
const PaintedCaptions: React.FC = () => {
  const t = useSeconds();
  const pageIndex = SHOTS.findIndex((s) => t >= s.start && t < s.end);
  const page = PAGES[Math.max(0, pageIndex)];
  const shot = SHOTS[Math.max(0, pageIndex)];
  const pageOpacity = interpolate(t, [shot.start, shot.start + 0.25, shot.end - 0.15, shot.end], [0, 1, 1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 90 }}>
      <div
        style={{
          fontFamily,
          fontStyle: "italic",
          fontWeight: 600,
          fontSize: 64,
          lineHeight: 1.2,
          maxWidth: 1500,
          textAlign: "center",
          opacity: pageOpacity,
          textShadow: "0 2px 18px rgba(0,0,0,0.95), 0 0 4px rgba(0,0,0,0.9)",
          padding: "10px 40px",
          background: "radial-gradient(ellipse at center, rgba(5,8,18,0.55) 0%, rgba(5,8,18,0) 70%)",
        }}
      >
        {page.map((w, i) => {
          const lit = interpolate(t, [w.start - 0.05, w.start + 0.15], [0, 1], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          });
          return (
            <span
              key={i}
              style={{
                color: w.accent ? "#f2b45a" : "#f4ead8",
                opacity: 0.28 + 0.72 * lit,
                display: "inline-block",
                translate: `0px ${interpolate(lit, [0, 1], [6, 0])}px`,
                marginRight: 16,
              }}
            >
              {w.text}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
