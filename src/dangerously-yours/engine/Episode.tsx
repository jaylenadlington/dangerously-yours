import { useMemo } from "react";
import { AbsoluteFill, Easing, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { CREAM, CRIMSON, elite, Graphic, INK } from "./graphics";
import { Beat, EpContext, Fx, LEAD, makeEp, PanelEvent, Plan, Plate, storyEnd, useEp, Visual } from "./model";
import { Sound } from "./Sound";

// Dangerously Yours engine: the ink-noir motion comic from dangerously-yours.md.
// Every episode is this component fed with its own plan.json; nothing here is episode-specific.
// Every panel slams in so its impact lands on the first word of its line.

const SLAM = 0.2;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

type Rect = { x: number; y: number; w: number; h: number; rot: number; border?: boolean };
const FULLS: Rect[] = [
  { x: 60, y: 50, w: 1800, h: 980, rot: 0 },
  { x: 200, y: 90, w: 1560, h: 880, rot: -2 },
  { x: 110, y: 70, w: 1700, h: 940, rot: 1.5 },
  { x: 150, y: 60, w: 1640, h: 950, rot: -1 },
  { x: 90, y: 80, w: 1740, h: 920, rot: 1 },
];
// Vertical (9:16, Shorts): every panel fills the whole screen (a tall crop of the art), so the feed never
// sees a letterboxed landscape video. Insets and small graphics sit as cards in the upper middle,
// clear of the hook title (top), the captions (lower third) and YouTube's buttons (right edge, bottom).
const FULL_V: Rect = { x: 0, y: 0, w: 1080, h: 1920, rot: 0, border: false };
const rectForVertical = (e: PanelEvent): Rect => {
  const side = e.index % 2 === 0;
  switch (e.layout) {
    case "inset":
      return { x: side ? 120 : 60, y: 470, w: 900, h: 506, rot: side ? 2.5 : -2.5 };
    case "graphic":
      return { x: side ? 520 : 100, y: 430, w: 460, h: 460, rot: side ? 3 : -3 };
    default:
      return FULL_V;
  }
};
const rectFor = (e: PanelEvent, vertical = false): Rect => {
  if (vertical) return rectForVertical(e);
  const side = e.index % 2 === 0;
  switch (e.layout) {
    case "wide":
      return { x: 40, y: 250, w: 1840, h: 580, rot: 0 };
    case "reveal":
      return { x: 30, y: 30, w: 1860, h: 1020, rot: 0 };
    case "title":
      return { x: 0, y: 0, w: 1920, h: 1080, rot: 0, border: false };
    case "inset":
      return { x: side ? 880 : 80, y: 400, w: 960, h: 560, rot: side ? 2.5 : -2.5 };
    case "graphic":
      return { x: side ? 1180 : 100, y: 330, w: 640, h: 640, rot: side ? 3 : -3 };
    default:
      return FULLS[e.index % FULLS.length];
  }
};
const covers = (e: PanelEvent | undefined) => (e ? (e.layout === "inset" || e.layout === "graphic" ? 0.35 : 0.65) : 0);

export const Episode: React.FC<{ plan: Plan }> = ({ plan }) => {
  const ep = useMemo(() => makeEp(plan), [plan]);
  return (
    <EpContext.Provider value={ep}>
      <EpisodeBody />
    </EpContext.Provider>
  );
};

const EpisodeBody: React.FC = () => {
  const { fps } = useVideoConfig();
  const { events, plan, info } = useEp();
  return (
    <AbsoluteFill style={{ backgroundColor: INK }}>
      <Shake>
        {events.map((e, i) => {
          const from = Math.max(0, Math.round((e.t - LEAD) * fps));
          const until = events[i + 3] ? Math.round((events[i + 3].t - LEAD) * fps) + 2 : Math.round(info.duration * fps);
          return (
            <Sequence key={i} name={`${e.index + 1}. ${e.visual[0] === "img" ? e.visual[1] : `G ${e.visual[1]}`} (line ${plan.beats[e.beat].sentence + 1})`} from={from} durationInFrames={Math.max(1, until - from)}>
              <Panel e={e} fromSec={from / fps} />
            </Sequence>
          );
        })}
      </Shake>
      <Captions />
      <Halftone />
      {info.clip?.hook ? <HookTitle text={info.clip.hook} /> : null}
      {info.clip ? <EndCard /> : <EndFade />}
      {!info.clip && info.endscreen?.seconds ? <EndScreen /> : null}
      <Sound />
    </AbsoluteFill>
  );
};

/* ---------------------------------------------------------------- panel */

const Panel: React.FC<{ e: PanelEvent; fromSec: number }> = ({ e, fromSec }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { events, plan } = useEp();
  const { width, height } = useVideoConfig();
  const local = frame / fps;
  const t = fromSec + local; // clip time
  const R = rectFor(e, height > width);
  const first = e.index === 0;
  const land = interpolate(local, [0, SLAM], [0, 1], { ...clamp, easing: Easing.bezier(0.6, 0, 0.9, 0.6) });
  const n1 = events[e.index + 1];
  const n2 = events[e.index + 2];
  const buried =
    (n1 ? interpolate(t, [n1.t - LEAD + SLAM, n1.t + 0.3], [0, covers(n1)], clamp) : 0) +
    (n2 ? interpolate(t, [n2.t - LEAD + SLAM, n2.t + 0.3], [0, 0.15], clamp) : 0);
  const flash = first ? 0 : interpolate(local, [SLAM, SLAM + 0.1], [0.75, 0], clamp);
  const beat = plan.beats[e.beat];
  const fx: Fx[] = e.main ? beat.fx ?? [] : [];
  const shiverFx = fx.find((f) => f.kind === "shiver") as { amp: number } | undefined;
  const shiver = shiverFx ? shiverFx.amp : 0;
  const sx = shiver ? Math.sin(t * 61) * shiver : 0;
  const sy = shiver ? Math.cos(t * 47) * shiver * 0.6 : 0;
  return (
    <AbsoluteFill>
      <div
        style={{
          position: "absolute",
          left: R.x,
          top: R.y,
          width: R.w,
          height: R.h,
          rotate: `${R.rot + (first ? 0 : (1 - land) * (e.index % 2 ? 6 : -6))}deg`,
          scale: String(first ? interpolate(local, [0, 0.8], [1.06, 1], clamp) : 1 + (1 - land) * 0.35),
          opacity: first ? interpolate(local, [0, 0.4], [0, 1], clamp) : land > 0 ? 1 : 0,
          translate: `${sx}px ${sy}px`,
          border: R.border === false ? "none" : `10px solid ${INK}`,
          outline: R.border === false ? "none" : `5px solid ${CREAM}`,
          boxShadow: R.border === false ? "none" : "18px 22px 0 rgba(0,0,0,0.6)",
          overflow: "hidden",
          background: "#111",
        }}
      >
        <VisualLayer v={e.visual} t={t} start={e.t} />
        <Effects fx={fx} t={t} beat={beat} />
        <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
        <AbsoluteFill style={{ background: "#000", opacity: Math.min(0.8, buried) }} />
      </div>
    </AbsoluteFill>
  );
};

const VisualLayer: React.FC<{ v: Visual; t: number; start: number }> = ({ v, t, start }) => {
  const { info, snow } = useEp();
  // images not generated yet render as a labelled placeholder (the pre-flight check blocks the final render)
  const src = (id: string) => (info.imageFiles[id] ? staticFile(info.imageFiles[id]) : null);
  const age = t - start;
  if (v[0] === "g") {
    if (v[1] === "split") {
      const [a, b] = v[2] as string[];
      return (
        <AbsoluteFill style={{ flexDirection: "row" }}>
          <div style={{ flex: 1, overflow: "hidden", borderRight: `10px solid ${INK}` }}>
            {src(a) ? <Img src={src(a)!} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "50% 60%", scale: String(1.25 + age * 0.02) }} /> : <Missing id={a} />}
          </div>
          <div style={{ flex: 1, overflow: "hidden" }}>
            {src(b) ? <Img src={src(b)!} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "50% 60%", scale: String(1.25 + age * 0.02) }} /> : <Missing id={b} />}
          </div>
        </AbsoluteFill>
      );
    }
    return <Graphic kind={v[1]} value={v[2]} t={age + LEAD} />;
  }
  const id = v[1];
  const file = src(id);
  if (!file) return <Missing id={id} />;
  const framing = String(v[2] ?? "full");
  const close = framing.startsWith("close");
  const [fx, fy] = framing.includes(":") ? framing.split(":")[1].split(",").map(Number) : [0.5, 0.5];
  const push = interpolate(age, [0, 6], [0, 1], clamp);
  const { width, height } = useVideoConfig();
  const zoom = height > width ? (close ? 1.2 : 1.0) : close ? 1.6 : 1.03;
  return (
    <AbsoluteFill style={{ scale: String(zoom + push * 0.08), transformOrigin: `${fx * 100}% ${fy * 100}%` }}>
      <Img src={file} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: `${fx * 100}% ${fy * 100}%` }} />
      {(info.plates[id] ?? []).map((p, i) => (
        <PlateOverlay key={i} p={p} />
      ))}
      {snow.has(id) ? <SnowStreaks seed={id.length + id.charCodeAt(2)} t={t} /> : null}
    </AbsoluteFill>
  );
};

const Missing: React.FC<{ id: string }> = ({ id }) => (
  <AbsoluteFill style={{ background: "#2a2a2a", alignItems: "center", justifyContent: "center", fontFamily: elite, fontSize: 64, color: CREAM }}>
    {id} · not generated yet
  </AbsoluteFill>
);

// Image models can't be trusted with lettering, so plates (room numbers, signs) are drawn in code.
const PlateOverlay: React.FC<{ p: Plate }> = ({ p }) => (
  <div
    style={{
      position: "absolute",
      left: `${p.left}%`,
      top: `${p.top}%`,
      width: `${p.w}%`,
      height: `${p.h}%`,
      background: p.bg ?? CRIMSON,
      border: p.border === false ? "none" : `4px solid ${INK}`,
      borderRadius: 6,
      display: "flex",
      alignItems: "center",
      justifyContent: "center",
      fontFamily: elite,
      fontSize: p.size ?? 58,
      letterSpacing: p.spacing ?? 0,
      whiteSpace: "nowrap",
      color: p.color ?? CREAM,
    }}
  >
    {p.text}
  </div>
);

const SnowStreaks: React.FC<{ seed: number; t: number }> = ({ seed, t }) => (
  <svg viewBox="0 0 1920 1080" preserveAspectRatio="none" style={{ position: "absolute", inset: 0, width: "100%", height: "100%" }}>
    {new Array(110).fill(0).map((_, i) => {
      const r = (k: number) => {
        const x = Math.sin((seed + i) * 12.9898 + k * 78.233) * 43758.5453;
        return x - Math.floor(x);
      };
      const speed = 380 + r(1) * 420;
      const len = 14 + r(2) * 26;
      const y = ((r(3) * 1200 + t * speed) % 1200) - 60;
      const x = ((r(4) * 2300 + t * speed * 0.6) % 2300) - 200;
      return <line key={i} x1={x} y1={y} x2={x + len * 0.6} y2={y + len} stroke="#f4f4f4" strokeWidth={2 + r(5) * 2.5} strokeLinecap="round" opacity={0.8} />;
    })}
  </svg>
);

/* ---------------------------------------------------------------- story effects (from beat.fx) */

const wordTime = (beat: { words: { start: number }[] }, i: number) => beat.words[Math.min(i, beat.words.length - 1)].start;

const Effects: React.FC<{ fx: Fx[]; t: number; beat: Beat }> = ({ fx, t, beat }) => {
  if (!fx.length) return null;
  const parts: React.ReactNode[] = [];
  const has = (k: Fx["kind"]) => fx.find((f) => f.kind === k);
  const dark = has("dark") as { word: number; amount?: number } | undefined;
  if (dark) {
    // the lights die on a word
    const w = wordTime(beat, dark.word);
    parts.push(<AbsoluteFill key="dark" style={{ background: "#000", opacity: interpolate(t, [w, w + 0.5], [0, dark.amount ?? 0.82], clamp) }} />);
  }
  if (has("breath")) parts.push(<Breath key="breath" t={t - beat.start} />);
  const frost = has("frost") as { word: number } | undefined;
  if (frost) {
    const w = wordTime(beat, frost.word);
    parts.push(<Frost key="frost" p={interpolate(t, [w, w + 2.2], [0, 1], clamp)} />);
  }
  if (has("vignette")) {
    const p = interpolate(t, [beat.start, beat.start + 0.6], [0, 1], clamp);
    parts.push(<AbsoluteFill key="vig" style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 40%, rgba(150,10,20,0.8) 100%)", opacity: p, mixBlendMode: "multiply" }} />);
  }
  const glow = has("glow") as { x: number; y: number } | undefined;
  if (glow)
    parts.push(
      <AbsoluteFill key="glow" style={{ background: `radial-gradient(circle at ${glow.x}% ${glow.y}%, rgba(179,18,29,0.6), rgba(179,18,29,0) 30%)`, opacity: interpolate(t, [beat.start, beat.start + 1.2], [0, 1], clamp) }} />,
    );
  const hb = has("heartbeat") as { word: number } | undefined;
  if (hb) {
    const w = wordTime(beat, hb.word);
    const p = interpolate(t, [w, w + 0.7], [0, 1], clamp);
    parts.push(
      <AbsoluteFill key="ring" style={{ alignItems: "center", justifyContent: "center" }}>
        <div style={{ width: 200 + p * 900, height: 200 + p * 900, borderRadius: "50%", border: `${14 * (1 - p) + 2}px solid ${CRIMSON}`, opacity: p > 0 ? 1 - p : 0 }} />
      </AbsoluteFill>,
    );
  }
  if (has("warm")) parts.push(<AbsoluteFill key="warm" style={{ background: "rgba(179,18,29,0.25)", mixBlendMode: "soft-light", opacity: interpolate(t, [beat.start, beat.start + 1.5], [0, 1], clamp) }} />);
  if (has("flashback")) {
    // grain and a soft cream edge
    parts.push(
      <AbsoluteFill key="fb" style={{ background: "radial-gradient(ellipse at center, rgba(239,232,210,0) 45%, rgba(239,232,210,0.55) 100%)" }}>
        <AbsoluteFill style={{ opacity: 0.25, backgroundImage: "radial-gradient(circle, #fff 1px, transparent 1.6px)", backgroundSize: "5px 5px", translate: `${(Math.floor(t * 12) % 5) * 1.3}px ${(Math.floor(t * 12) % 3) * 1.7}px` }} />
      </AbsoluteFill>,
    );
  }
  return <>{parts}</>;
};

const Breath: React.FC<{ t: number }> = ({ t }) => (
  <AbsoluteFill>
    {[0, 0.35, 0.7].map((d, i) => {
      const p = interpolate(t, [0.4 + d, 2.2 + d], [0, 1], clamp);
      return (
        <div
          key={i}
          style={{
            position: "absolute",
            left: `${60 + p * 30}%`,
            top: `${28 - p * 8 + i * 3}%`,
            width: 120 + p * 260,
            height: 70 + p * 140,
            borderRadius: "50%",
            background: "radial-gradient(ellipse, rgba(255,255,255,0.55), rgba(255,255,255,0) 70%)",
            opacity: p > 0 ? (1 - p) * 0.9 : 0,
            filter: "blur(6px)",
          }}
        />
      );
    })}
  </AbsoluteFill>
);

// Feathery frost creeping in from the edges, drawn as branching white strokes.
const Frost: React.FC<{ p: number }> = ({ p }) => (
  <svg viewBox="0 0 1600 900" preserveAspectRatio="none" style={{ position: "absolute", inset: 0, width: "100%", height: "100%", opacity: 0.85 }}>
    {new Array(16).fill(0).map((_, i) => {
      const edge = i % 4;
      const k = ((i * 97) % 100) / 100;
      const [x0, y0, ang] =
        edge === 0 ? [k * 1600, 0, 90] : edge === 1 ? [1600, k * 900, 180] : edge === 2 ? [k * 1600, 900, 270] : [0, k * 900, 0];
      const len = 380 * p * (0.6 + ((i * 37) % 40) / 100);
      const rad = (ang * Math.PI) / 180;
      const x1 = x0 + Math.cos(rad) * len;
      const y1 = y0 + Math.sin(rad) * len;
      return (
        <g key={i} stroke="#f4f7ff" strokeLinecap="round" fill="none">
          <line x1={x0} y1={y0} x2={x1} y2={y1} strokeWidth={3} />
          {[0.25, 0.45, 0.65, 0.85].map((f, j) => {
            const bx = x0 + Math.cos(rad) * len * f;
            const by = y0 + Math.sin(rad) * len * f;
            const bl = len * 0.28 * (1 - f * 0.5);
            return (
              <g key={j}>
                <line x1={bx} y1={by} x2={bx + Math.cos(rad + 0.7) * bl} y2={by + Math.sin(rad + 0.7) * bl} strokeWidth={2} />
                <line x1={bx} y1={by} x2={bx + Math.cos(rad - 0.7) * bl} y2={by + Math.sin(rad - 0.7) * bl} strokeWidth={2} />
              </g>
            );
          })}
        </g>
      );
    })}
  </svg>
);

/* ---------------------------------------------------------------- page-level layers */

const Shake: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { events } = useEp();
  const t = frame / fps;
  let dx = 0;
  let dy = 0;
  for (const e of events) {
    if (e.index === 0) continue;
    const since = t - (e.t - LEAD + SLAM);
    if (since < 0 || since > 0.22) continue;
    const amp = (1 - since / 0.22) * (e.layout === "inset" || e.layout === "graphic" ? 7 : 14);
    const n = Math.floor(t * 60) + e.index;
    dx += ((Math.sin(n * 12.9898) * 43758.5453) % 1) * amp;
    dy += ((Math.sin(n * 78.233) * 12543.123) % 1) * amp;
  }
  return <AbsoluteFill style={{ translate: `${dx}px ${dy}px` }}>{children}</AbsoluteFill>;
};

// One cream caption box per line, typed letter by letter as the narrator speaks.
const Captions: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const { plan } = useEp();
  const t = frame / fps;
  let bi = -1;
  for (let i = 0; i < plan.beats.length; i++) if (plan.beats[i].start - LEAD <= t) bi = i;
  if (bi < 0) return null;
  const b = plan.beats[bi];
  if (b.visual[0] === "g" && (b.visual[1] === "title" || b.visual[1] === "num")) return null;
  if (t > b.words[b.words.length - 1].end + 2.5) return null;
  const left = bi % 2 === 0;
  const long = b.text.length > 110;
  const accent = new Set(b.accent.map((a) => a.replace(/["“”]/g, "")));
  const vertical = height > width;
  // vertical: the lower third, clear of YouTube's buttons on the right and title at the bottom
  const place = vertical
    ? { top: 1120, left: 50, right: 150, fontSize: long ? 48 : 56 }
    : { top: 40, [left ? "left" : "right"]: 46, maxWidth: long ? 980 : 900, fontSize: long ? 38 : 44 };
  return (
    <div
      style={{
        position: "absolute",
        ...place,
        background: "#f1e8d2",
        border: `5px solid ${INK}`,
        boxShadow: `8px 8px 0 ${INK}`,
        padding: "16px 24px 14px",
        fontFamily: elite,
        lineHeight: 1.22,
        color: "#111",
        rotate: left ? "-1deg" : "1deg",
      }}
    >
      {b.words.map((w, i) => {
        if (t < w.start - 0.03) return null;
        const chars = Math.ceil(interpolate(t, [w.start - 0.03, Math.max(w.start + 0.05, w.end - 0.05)], [0, w.word.length], clamp));
        const isAccent = accent.has(w.word.replace(/["“”]/g, ""));
        return (
          <span key={i} style={{ color: isAccent ? CRIMSON : undefined, fontWeight: isAccent ? 700 : 400 }}>
            {w.word.slice(0, chars)}
            {i < b.words.length - 1 ? " " : ""}
          </span>
        );
      })}
    </div>
  );
};

// Shorts: a big hook line at the top from the first frame, so the feed sees the danger before it can swipe.
// "/" breaks a line; the last line is crimson.
const HookTitle: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  if (height <= width) return null;
  const t = frame / fps;
  const lines = text.split("/").map((l) => l.trim());
  const pop = interpolate(t, [0, 0.25], [1.12, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <div style={{ position: "absolute", top: 0, left: 0, right: 0, height: 560, background: "linear-gradient(rgba(0,0,0,0.88), rgba(0,0,0,0.55) 60%, rgba(0,0,0,0))" }} />
      <div style={{ position: "absolute", top: 150, left: 60, right: 60, textAlign: "center", scale: String(pop) }}>
        {lines.map((l, i) => (
          <div key={i} style={{ fontFamily: elite, fontWeight: 700, fontSize: 84, lineHeight: 1.08, color: i === lines.length - 1 ? CRIMSON : CREAM, textShadow: "0 4px 0 #000, 0 0 18px rgba(0,0,0,0.9)" }}>
            {l}
          </div>
        ))}
      </div>
    </AbsoluteFill>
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

const EndFade: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { plan } = useEp();
  const last = plan.beats[plan.beats.length - 1];
  const end = last.words[last.words.length - 1].end;
  return <AbsoluteFill style={{ background: "#000", opacity: interpolate(frame / fps, [end + 0.3, end + 1.2], [0, 1], clamp) }} />;
};

// Shorts end on a card pointing to the full episode.
const EndCard: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { plan, info } = useEp();
  const last = plan.beats[plan.beats.length - 1];
  const end = last.words[last.words.length - 1].end;
  const t = frame / fps;
  const p = interpolate(t, [end + 0.25, end + 0.75], [0, 1], clamp);
  const text = info.clip!.endCard;
  const typed = Math.ceil(interpolate(t, [end + 0.6, end + 1.5], [0, text.length], clamp));
  return (
    <AbsoluteFill style={{ background: `rgba(11,11,11,${0.92 * p})`, alignItems: "center", justifyContent: "center", opacity: p, padding: 80 }}>
      <div style={{ fontFamily: elite, fontSize: 40, color: CRIMSON, letterSpacing: 6, marginBottom: 40 }}>DANGEROUSLY YOURS</div>
      <div style={{ fontFamily: elite, fontSize: 64, color: CREAM, textAlign: "center", lineHeight: 1.25, minHeight: 170 }}>{text.slice(0, typed)}</div>
      <div style={{ marginTop: 48, height: 6, width: interpolate(t, [end + 0.6, end + 1.5], [0, 520], clamp), background: CRIMSON }} />
    </AbsoluteFill>
  );
};

// YouTube end-screen hold: ink-noir page with marked spaces where the end-screen elements go
// (video box on the left, subscribe circle on the right) and the episode's closing question.
const EndScreen: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { info } = useEp();
  const t = frame / fps;
  const s0 = storyEnd(info);
  const p = interpolate(t, [s0 - 0.2, s0 + 0.6], [0, 1], clamp);
  if (p <= 0) return null;
  const q = info.endscreen!.prompt;
  const typed = Math.ceil(interpolate(t, [s0 + 0.5, s0 + 0.5 + q.length * 0.045], [0, q.length], clamp));
  const slot = { border: `5px solid ${CREAM}`, outline: `10px solid ${INK}`, boxShadow: "18px 22px 0 rgba(0,0,0,0.6)", background: "#151515" } as const;
  return (
    <AbsoluteFill style={{ background: INK, opacity: p }}>
      <AbsoluteFill style={{ opacity: 0.18, backgroundImage: "radial-gradient(circle, #fff 1.4px, transparent 1.8px)", backgroundSize: "9px 9px", mixBlendMode: "screen" }} />
      <div style={{ position: "absolute", top: 80, width: "100%", textAlign: "center", fontFamily: elite, fontSize: 44, letterSpacing: 10, color: CRIMSON }}>DANGEROUSLY YOURS</div>
      {/* video element: about 47% of the width, as YouTube's editor draws it */}
      <div style={{ position: "absolute", left: 150, top: 300, width: 900, height: 506, ...slot }} />
      {/* subscribe element */}
      <div style={{ position: "absolute", left: 1290, top: 343, width: 420, height: 420, borderRadius: "50%", ...slot }} />
      <div style={{ position: "absolute", left: 1180, top: 800, width: 640, textAlign: "center", fontFamily: elite, fontSize: 40, color: CREAM }}>more every week</div>
      <div style={{ position: "absolute", bottom: 90, width: "100%", textAlign: "center", fontFamily: elite, fontSize: 60, color: CREAM }}>
        {q.slice(0, typed)}
      </div>
    </AbsoluteFill>
  );
};
