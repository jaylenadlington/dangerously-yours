import { loadFont as loadCaveat } from "@remotion/google-fonts/Caveat";
import { loadFont as loadHomemade } from "@remotion/google-fonts/HomemadeApple";
import { loadFont as loadBelle } from "@remotion/google-fonts/LaBelleAurore";
import { loadFont as loadReenie } from "@remotion/google-fonts/ReenieBeanie";
import { loadFont as loadElite } from "@remotion/google-fonts/SpecialElite";
import { AbsoluteFill, Easing, interpolate } from "remotion";

// Code-drawn ink graphics for Dangerously Yours (dangerously-yours.md):
// cream paper, black ink, one crimson accent. Used wherever exact text or
// numbers must appear, because image models can't be trusted with them.

export const INK = "#0b0b0b";
export const CREAM = "#efe8d2";
export const CRIMSON = "#b3121d";

export const { fontFamily: elite } = loadElite("normal", { weights: ["400"], subsets: ["latin"] });
const { fontFamily: hand1 } = loadHomemade("normal", { weights: ["400"], subsets: ["latin"] });
const { fontFamily: hand2 } = loadCaveat("normal", { weights: ["500"], subsets: ["latin"] });
const { fontFamily: hand3 } = loadBelle("normal", { weights: ["400"], subsets: ["latin"] });
const { fontFamily: hand4 } = loadReenie("normal", { weights: ["400"], subsets: ["latin"] });
const HANDS = [hand1, hand2, hand3, hand4];

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// t = seconds since the graphic appeared.
export type GProps = { kind: string; value: unknown; t: number };

export const Graphic: React.FC<GProps> = ({ kind, value, t }) => {
  switch (kind) {
    case "clock":
      return <Clock value={String(value)} t={t} />;
    case "thermo":
      return <Thermo value={Number(value)} t={t} />;
    case "title":
      return <Title text={String(value)} t={t} />;
    case "num":
      return <BigNumber text={String(value)} t={t} />;
    case "tally":
      return <Tally count={Number(value)} t={t} />;
    case "year":
      return <YearStamp text={String(value)} t={t} />;
    case "book":
      return <BookPage lines={value as string[]} t={t} />;
    case "bookflip":
      return <BookFlip {...(value as { years: string[]; lines: string[] })} t={t} />;
    case "bookrepeat":
      return <BookRepeat {...(value as { text: string; years: string[] })} t={t} />;
    case "bookclerks":
      return <BookClerks rows={(value as { rows: [string, string, number][] }).rows} t={t} />;
    case "bookline":
      return <BookLine text={String(value)} t={t} />;
    case "bookblank":
      return <BookBlank text={(value as { text: string }).text} t={t} />;
    case "calendar":
      return <Calendar {...(value as { month: string; day: number; left?: string })} t={t} />;
    case "onair":
      return <OnAir state={String(value ?? "on")} t={t} />;
    case "waveform":
      return <Waveform level={Number(value)} t={t} />;
    case "monitor":
      return <Monitor {...(value as MonitorSpec)} t={t} />;
    case "phone":
      return <Phone {...(value as { app: string; from: string; text: string; kind?: string })} t={t} />;
    default:
      return <AbsoluteFill style={{ background: CREAM }} />;
  }
};

const Paper: React.FC<{ children: React.ReactNode; dark?: boolean }> = ({ children, dark }) => (
  <AbsoluteFill style={{ background: dark ? INK : CREAM, overflow: "hidden" }}>
    {children}
    <AbsoluteFill
      style={{
        opacity: dark ? 0.12 : 0.22,
        backgroundImage: `radial-gradient(circle, ${dark ? "#fff" : "#000"} 1.4px, transparent 1.8px)`,
        backgroundSize: "8px 8px",
        mixBlendMode: dark ? "screen" : "multiply",
      }}
    />
    <AbsoluteFill style={{ boxShadow: "inset 0 0 120px rgba(0,0,0,0.45)" }} />
  </AbsoluteFill>
);

/* ---------- clock ---------- */
const Clock: React.FC<{ value: string; t: number }> = ({ value, t }) => {
  // "8:40", "1:00", or "12:00>6:00" (an arc sweeping six hours)
  const [from, to] = value.includes(">") ? value.split(">") : [null, value];
  const toAngles = (v: string) => {
    const [h, m] = v.split(":").map(Number);
    return { hour: ((h % 12) + m / 60) * 30, minute: m * 6 };
  };
  const end = toAngles(to as string);
  const sweep = interpolate(t, [0.05, 0.55], [0, 1], { ...clamp, easing: Easing.bezier(0.3, 1.3, 0.5, 1) });
  const arcP = from ? interpolate(t, [0.3, 1.6], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) }) : 0;
  const start = from ? toAngles(from) : { hour: 0, minute: 0 };
  const hour = from ? start.hour + (end.hour - start.hour + (end.hour < start.hour ? 360 : 0)) * arcP : end.hour * sweep;
  const minute = from ? start.minute : end.minute * sweep + 360 * (1 - sweep);
  const arcEnd = start.hour + (end.hour - start.hour + (end.hour < start.hour ? 360 : 0)) * arcP;
  const polar = (a: number, r: number) => [500 + r * Math.sin((a * Math.PI) / 180), 500 - r * Math.cos((a * Math.PI) / 180)];
  const [ax, ay] = polar(start.hour, 330);
  const [bx, by] = polar(arcEnd, 330);
  return (
    <Paper>
      <svg viewBox="0 0 1000 1000" style={{ width: "100%", height: "100%" }} preserveAspectRatio="xMidYMid meet">
        <circle cx={500} cy={500} r={440} fill={INK} />
        <circle cx={500} cy={500} r={410} fill={CREAM} />
        {from && arcP > 0 ? (
          <path d={`M 500 500 L ${ax} ${ay} A 330 330 0 ${arcEnd - start.hour > 180 ? 1 : 0} 1 ${bx} ${by} Z`} fill={CRIMSON} opacity={0.35} />
        ) : null}
        {new Array(12).fill(0).map((_, i) => {
          const [x, y] = polar(i * 30, 340);
          return (
            <text key={i} x={x} y={y + 22} textAnchor="middle" fontFamily={elite} fontSize={62} fill={INK}>
              {i === 0 ? 12 : i}
            </text>
          );
        })}
        <rect x={488} y={500 - 210} width={24} height={210} rx={10} fill={INK} transform={`rotate(${hour} 500 500)`} />
        <rect x={492} y={500 - 320} width={16} height={320} rx={8} fill={CRIMSON} transform={`rotate(${minute} 500 500)`} />
        <circle cx={500} cy={500} r={24} fill={INK} />
      </svg>
    </Paper>
  );
};

/* ---------- thermometer ---------- */
const Thermo: React.FC<{ value: number; t: number }> = ({ value, t }) => {
  // cold scale for snow, hot scale for a heatwave
  const hot = value > 80;
  const lo = hot ? 40 : -20, hi = hot ? 110 : 80;
  const p = interpolate(t, [0.05, 0.9], [hot ? lo : hi, value], { ...clamp, easing: Easing.out(Easing.cubic) });
  const y = (v: number) => 860 - ((v - lo) / (hi - lo)) * 680;
  return (
    <Paper>
      <svg viewBox="0 0 1000 1000" style={{ width: "100%", height: "100%" }} preserveAspectRatio="xMidYMid meet">
        <rect x={340} y={130} width={90} height={760} rx={45} fill={INK} />
        <rect x={358} y={150} width={54} height={720} rx={27} fill={CREAM} />
        <circle cx={385} cy={890} r={80} fill={INK} />
        <circle cx={385} cy={890} r={60} fill={CRIMSON} />
        <rect x={368} y={y(p)} width={34} height={890 - y(p)} fill={CRIMSON} />
        {(hot ? [40, 60, 80, 100] : [-20, 0, 20, 40, 60, 80]).map((v) => (
          <g key={v}>
            <rect x={300} y={y(v) - 3} width={40} height={6} fill={INK} />
            <text x={285} y={y(v) + 14} textAnchor="end" fontFamily={elite} fontSize={42} fill={INK}>
              {v}
            </text>
          </g>
        ))}
        <text x={720} y={560} textAnchor="middle" fontFamily={elite} fontSize={230} fill={INK}>
          {Math.round(p)}°
        </text>
      </svg>
    </Paper>
  );
};

/* ---------- title card ---------- */
const Title: React.FC<{ text: string; t: number }> = ({ text, t }) => {
  const words = text.split(" ");
  return (
    <Paper dark>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", gap: 10 }}>
        {words.map((w, i) => {
          const p = interpolate(t, [i * 0.18, i * 0.18 + 0.16], [0, 1], clamp);
          return (
            <div
              key={i}
              style={{
                fontFamily: elite,
                fontSize: i === words.length - 1 ? 260 : 120,
                letterSpacing: i === words.length - 1 ? 24 : 18,
                color: i === words.length - 1 ? CRIMSON : CREAM,
                lineHeight: 1,
                opacity: p,
                scale: String(1 + (1 - p) * 0.4),
              }}
            >
              {w}
            </div>
          );
        })}
        <div style={{ width: interpolate(t, [0.3, 0.8], [0, 900], clamp), height: 10, background: CRIMSON, marginTop: 30 }} />
      </AbsoluteFill>
    </Paper>
  );
};

/* ---------- big counted number ---------- */
const BigNumber: React.FC<{ text: string; t: number }> = ({ text, t }) => {
  const p = interpolate(t, [0, 0.12], [0, 1], clamp);
  return (
    <Paper>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div style={{ fontFamily: hand1, fontSize: text.length > 2 ? 360 : 520, color: CRIMSON, scale: String(1.5 - 0.5 * p), opacity: p, rotate: "-4deg", lineHeight: 1 }}>
          {text}
        </div>
      </AbsoluteFill>
    </Paper>
  );
};

/* ---------- tally marks ---------- */
const Tally: React.FC<{ count: number; t: number }> = ({ count, t }) => {
  const shown = interpolate(t, [0.05, 0.05 + count * 0.12], [0, count], clamp);
  return (
    <Paper>
      <svg viewBox="0 0 1000 1000" style={{ width: "100%", height: "100%" }} preserveAspectRatio="xMidYMid meet">
        {new Array(count).fill(0).map((_, i) => {
          const k = Math.min(1, Math.max(0, shown - i));
          const group = Math.floor(i / 5);
          const inGroup = i % 5;
          const gx = 240 + group * 420;
          if (inGroup === 4) {
            return <line key={i} x1={gx - 40} y1={640} x2={gx - 40 + 400 * k} y2={640 - 300 * k} stroke={CRIMSON} strokeWidth={26} strokeLinecap="round" />;
          }
          const x = gx + inGroup * 80;
          return <line key={i} x1={x} y1={330} x2={x + 6 * k} y2={330 + 360 * k} stroke={INK} strokeWidth={26} strokeLinecap="round" />;
        })}
      </svg>
    </Paper>
  );
};

/* ---------- year stamp ---------- */
const YearStamp: React.FC<{ text: string; t: number }> = ({ text, t }) => {
  const p = interpolate(t, [0, 0.14], [0, 1], clamp);
  return (
    <Paper>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div
          style={{
            fontFamily: elite,
            fontSize: text.length > 4 ? 220 : 300,
            color: CRIMSON,
            border: `14px solid ${CRIMSON}`,
            padding: "10px 50px",
            rotate: "-6deg",
            opacity: p * 0.95,
            scale: String(1.6 - 0.6 * p),
          }}
        >
          {text}
        </div>
      </AbsoluteFill>
    </Paper>
  );
};

/* ---------- guest book ---------- */
const Ledger: React.FC<{ children: React.ReactNode; zoom?: number }> = ({ children, zoom = 1 }) => (
  <Paper>
    <AbsoluteFill style={{ scale: String(zoom) }}>
      {new Array(12).fill(0).map((_, i) => (
        <div key={i} style={{ position: "absolute", left: "6%", right: "6%", top: `${14 + i * 7.2}%`, height: 3, background: "rgba(11,11,11,0.25)" }} />
      ))}
      <div style={{ position: "absolute", left: "16%", top: "6%", bottom: "4%", width: 4, background: "rgba(179,18,29,0.55)" }} />
      {children}
    </AbsoluteFill>
  </Paper>
);

// Write-on reveal for one handwritten line.
const Written: React.FC<{ text: string; t: number; delay: number; dur?: number; font?: string; size?: number; color?: string; strike?: boolean }> = ({
  text, t, delay, dur = 0.7, font = hand1, size = 70, color = INK, strike,
}) => {
  const p = interpolate(t, [delay, delay + dur], [0, 1], clamp);
  return (
    <div style={{ position: "relative", display: "inline-block", fontFamily: font, fontSize: size, color, whiteSpace: "nowrap", clipPath: `inset(-20% ${100 - p * 100}% -20% -5%)` }}>
      {text}
      {strike ? <div style={{ position: "absolute", left: "-3%", right: "-3%", top: "55%", height: 8, background: CRIMSON, rotate: "-2deg" }} /> : null}
    </div>
  );
};

// lines[0] is the year; later lines are entries. Only the newest line is written on.
const BookPage: React.FC<{ lines: string[]; t: number }> = ({ lines, t }) => {
  const [year, ...entries] = lines;
  const shown = entries.filter((e) => e !== "");
  return (
    <Ledger>
      <div style={{ position: "absolute", left: "19%", top: "3%" }}>
        <Written text={year} t={t} delay={entries.length === 0 ? 0.05 : -5} font={elite} size={90} color={CRIMSON} />
      </div>
      {shown.map((e, i) => {
        // "~~x~~" = struck-through line; "!!x" = big crimson scrawl
        const strike = e.startsWith("~~");
        const isNotYet = e.startsWith("!!");
        const text = e.replace(/~~/g, "").replace(/^!!/, "");
        const isNew = i === shown.length - 1;
        return (
          <div key={i} style={{ position: "absolute", left: "19%", top: `${16 + i * 14.4}%` }}>
            <Written
              text={text}
              t={t}
              delay={isNew ? 0.05 : -5}
              dur={isNew ? Math.min(1.1, 0.25 + text.length * 0.05) : 0.5}
              font={isNotYet ? hand4 : hand1}
              size={isNotYet ? 120 : 72}
              color={isNotYet ? CRIMSON : INK}
              strike={strike}
            />
          </div>
        );
      })}
    </Ledger>
  );
};

const BookFlip: React.FC<{ years: string[]; lines: string[]; t: number }> = ({ years, lines, t }) => {
  const idx = Math.min(years.length - 1, Math.floor(interpolate(t, [0, 1.6], [0, years.length - 0.01], clamp)));
  const flip = (t * years.length) / 1.6 - Math.floor((t * years.length) / 1.6);
  return (
    <Ledger>
      <div style={{ position: "absolute", left: "19%", top: "3%", fontFamily: elite, fontSize: 90, color: CRIMSON }}>{years[idx]}</div>
      {lines.map((l, i) => (
        <div key={i} style={{ position: "absolute", left: "19%", top: `${16 + i * 14.4}%`, fontFamily: hand1, fontSize: 72, color: INK }}>
          {l}
        </div>
      ))}
      <AbsoluteFill style={{ background: CREAM, opacity: idx < years.length - 1 ? Math.max(0, 1 - flip * 3) * 0.9 : 0, translate: `${-flip * 100}% 0%` }} />
    </Ledger>
  );
};

const BookRepeat: React.FC<{ text: string; years: string[]; t: number }> = ({ text, years, t }) => {
  return (
    <Ledger>
      {years.map((y, i) => (
        <div key={y} style={{ position: "absolute", left: "8%", top: `${7 + i * 11.2}%`, display: "flex", gap: 60, alignItems: "baseline" }}>
          <span style={{ fontFamily: elite, fontSize: 48, color: CRIMSON, opacity: interpolate(t, [i * 0.08, i * 0.08 + 0.1], [0, 1], clamp) }}>{y}</span>
          <Written text={text} t={t} delay={i * 0.08} dur={0.25} size={58} />
        </div>
      ))}
    </Ledger>
  );
};

// rows: [year or "", text, hand]; hand 0 = the guest's hand, 1-3 = other clerks' handwriting
const BookClerks: React.FC<{ rows: [string, string, number][]; t: number }> = ({ rows, t }) => {
  return (
    <Ledger>
      {rows.map(([y, text, h], i) => (
        <div key={i} style={{ position: "absolute", left: "8%", top: `${8 + i * 14}%`, display: "flex", gap: 60, alignItems: "baseline" }}>
          <span style={{ fontFamily: elite, fontSize: 48, color: CRIMSON, width: 140 }}>{y}</span>
          <Written text={text} t={t} delay={i * 0.22} dur={0.4} font={h === 0 ? hand1 : HANDS[h]} size={h === 0 ? 60 : 74} color={h === 0 ? INK : "#3a2a20"} />
        </div>
      ))}
    </Ledger>
  );
};

const BookLine: React.FC<{ text: string; t: number }> = ({ text, t }) => (
  <Ledger zoom={1}>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      <Written text={text} t={t} delay={0.05} dur={0.8} font={hand3} size={190} color="#3a2a20" />
    </AbsoluteFill>
  </Ledger>
);

const BookBlank: React.FC<{ text: string; t: number }> = ({ text, t }) => (
  <Ledger zoom={interpolate(t, [0, 1.6], [1, 1.12], clamp)}>
    <div style={{ position: "absolute", left: "19%", top: "16%", fontFamily: HANDS[3], fontSize: 74, color: "#3a2a20" }}>{text}</div>
  </Ledger>
);

/* ---------- tear-off calendar (countdowns) ---------- */
// value: { month: "AUGUST", day: 9, left: "5 days left" }
const Calendar: React.FC<{ month: string; day: number; left?: string; t: number }> = ({ month, day, left, t }) => {
  const p = interpolate(t, [0, 0.18], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.6)) });
  return (
    <Paper>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div style={{ width: "74%", height: "80%", background: "#fffdf6", border: `10px solid ${INK}`, boxShadow: `14px 16px 0 ${INK}`, rotate: "-2deg", display: "flex", flexDirection: "column", scale: String(0.85 + 0.15 * p) }}>
          <div style={{ background: CRIMSON, color: CREAM, fontFamily: elite, fontSize: 78, letterSpacing: 10, textAlign: "center", padding: "18px 0 10px", borderBottom: `10px solid ${INK}` }}>{month}</div>
          <div style={{ flex: 1, minHeight: 0, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: elite, fontSize: left ? 250 : 320, lineHeight: 1, color: INK }}>{day}</div>
          {left ? (
            <div style={{ height: "24%", display: "flex", alignItems: "center", justifyContent: "center", borderTop: `4px dashed ${INK}` }}>
              <Written text={left} t={t} delay={0.25} dur={0.6} size={left.length > 11 ? 46 : 58} color={CRIMSON} />
            </div>
          ) : null}
        </div>
      </AbsoluteFill>
    </Paper>
  );
};

/* ---------- recording-booth On Air sign ---------- */
// value: "on" (buzzes on), "off" (dark), "flicker" (turns on by itself, unsteady)
const OnAir: React.FC<{ state: string; t: number }> = ({ state, t }) => {
  let lit = state === "off" ? 0 : interpolate(t, [0.1, 0.16, 0.22, 0.3, 0.36], [0, 1, 0.25, 1, 1], clamp);
  if (state === "flicker") lit = t < 0.5 ? 0 : 0.55 + 0.45 * Math.abs(Math.sin(t * 23) * Math.sin(t * 7.3));
  return (
    <Paper dark>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div style={{ position: "absolute", width: "95%", height: "70%", borderRadius: "50%", background: `radial-gradient(ellipse, rgba(179,18,29,${0.55 * lit}), rgba(179,18,29,0) 65%)` }} />
        <div
          style={{
            border: `12px solid ${INK}`,
            outline: `5px solid ${CREAM}`,
            background: lit > 0.05 ? CRIMSON : "#2a1214",
            color: lit > 0.05 ? "#fff3ee" : "#5a3a3c",
            fontFamily: elite,
            fontSize: 190,
            letterSpacing: 18,
            padding: "40px 70px 26px",
            textShadow: lit > 0.05 ? `0 0 ${30 * lit}px rgba(255,220,210,${0.9 * lit})` : "none",
            opacity: 0.35 + 0.65 * Math.max(lit, 0.15),
          }}
        >
          ON AIR
        </div>
      </AbsoluteFill>
    </Paper>
  );
};

/* ---------- voice waveform on a dark recording screen (her voice going) ---------- */
// value: 0..1 loudness; 0 draws a flat line
const Waveform: React.FC<{ level: number; t: number }> = ({ level, t }) => {
  const bars = 64;
  return (
    <Paper dark>
      <svg viewBox="0 0 1600 900" style={{ width: "100%", height: "100%" }} preserveAspectRatio="xMidYMid meet">
        <line x1={80} y1={450} x2={1520} y2={450} stroke="#4a4038" strokeWidth={4} />
        {new Array(bars).fill(0).map((_, i) => {
          const r = Math.abs(Math.sin(i * 12.9898) * 43758.5453) % 1;
          const scroll = interpolate(t, [0, 1.2], [0, 1], clamp);
          const shown = i / bars <= scroll;
          const h = shown ? Math.max(4, (60 + r * 320) * level * (0.6 + 0.4 * Math.sin(i * 0.7 + t * 2))) : 0;
          return <rect key={i} x={100 + i * 22.5} y={450 - h} width={12} height={h * 2} rx={6} fill={CREAM} opacity={0.9} />;
        })}
        <circle cx={150} cy={130} r={30} fill={CRIMSON} opacity={0.5 + 0.5 * Math.abs(Math.sin(t * 3))} />
        <text x={200} y={146} fontFamily={elite} fontSize={52} fill={CREAM}>REC</text>
      </svg>
    </Paper>
  );
};

/* ---------- sleep-lab heart monitor (one or two ECG traces) ---------- */
// value: { label: "ROOM 4 · ECG", lines: [{ name: "HR", bpm: 52 }, { name: "ARTIFACT", bpm: 78, offbeat: true, crimson: true }] }
// a line with flat: true draws a flat line; bpm "--" shows no reading
type MonitorLine = { name: string; bpm: number | string; flat?: boolean; offbeat?: boolean; crimson?: boolean };
type MonitorSpec = { label: string; lines: MonitorLine[] };
const ecg = (x: number, period: number, phase: number) => {
  // one heartbeat shape per period: small P bump, sharp QRS spike, T bump
  const u = (((x + phase) % period) + period) % period / period;
  const bump = (c: number, w: number, a: number) => a * Math.exp(-((u - c) ** 2) / (2 * w * w));
  return bump(0.18, 0.025, 0.12) - bump(0.33, 0.008, 0.18) + bump(0.36, 0.01, 1) - bump(0.39, 0.01, 0.3) + bump(0.6, 0.04, 0.22);
};
const Monitor: React.FC<MonitorSpec & { t: number }> = ({ label, lines, t }) => {
  const W0 = 160, W1 = 1300;
  const sweep = interpolate(t, [0, 2.2], [0, 1], clamp);
  const rows = lines.length;
  return (
    <Paper dark>
      <svg viewBox="0 0 1600 900" style={{ width: "100%", height: "100%" }} preserveAspectRatio="xMidYMid meet">
        <rect x={60} y={60} width={1480} height={780} rx={28} fill="none" stroke="#4a4038" strokeWidth={6} />
        {new Array(13).fill(0).map((_, i) => (
          <line key={i} x1={W0 + i * ((W1 - W0) / 12)} y1={150} x2={W0 + i * ((W1 - W0) / 12)} y2={800} stroke="#2a2420" strokeWidth={2} />
        ))}
        <text x={110} y={128} fontFamily={elite} fontSize={44} fill="#9a8f80" letterSpacing={4}>{label}</text>
        {lines.map((ln, r) => {
          const cy = rows === 1 ? 500 : 390 + r * 270;
          const colour = ln.crimson ? CRIMSON : CREAM;
          const bpm = typeof ln.bpm === "number" ? ln.bpm : 60;
          const period = (W1 - W0) / Math.max(2, bpm / 18);
          const pts: string[] = [];
          const end = W0 + (W1 - W0) * sweep;
          for (let x = W0; x <= end; x += 3) {
            const jitter = ln.offbeat ? 0.12 * period * Math.sin(Math.floor((x - W0) / period) * 2.7) : 0;
            const y = ln.flat ? 0 : ecg(x - W0, period, jitter);
            pts.push(`${x},${cy - y * 150}`);
          }
          return (
            <g key={r}>
              <text x={110} y={cy - 150} fontFamily={elite} fontSize={36} fill={colour} opacity={0.85} letterSpacing={3}>{ln.name}</text>
              <polyline points={pts.join(" ")} fill="none" stroke={colour} strokeWidth={7} strokeLinejoin="round" strokeLinecap="round" />
              {sweep < 1 ? <circle cx={end} cy={Number(pts[pts.length - 1]?.split(",")[1] ?? cy)} r={10} fill={colour} /> : null}
              <text x={1500} y={cy + 30} textAnchor="end" fontFamily={elite} fontSize={96} fill={colour}>{String(ln.bpm)}</text>
            </g>
          );
        })}
      </svg>
    </Paper>
  );
};

/* ---------- phone notification (emails, calls, reviews) ---------- */
// value: { app: "Mail", from: "Dana, producer", text: "...", kind?: "call" | "review" }
const Phone: React.FC<{ app: string; from: string; text: string; kind?: string; t: number }> = ({ app, from, text, kind, t }) => {
  const p = interpolate(t, [0, 0.25], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const ring = kind === "call" ? 1 + 0.04 * Math.sin(t * 30) * (Math.floor(t * 2) % 2) : 1;
  return (
    <Paper dark>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div style={{ width: "46%", height: "92%", background: "#111", border: `14px solid ${CREAM}`, borderRadius: 60, padding: "70px 34px", display: "flex", flexDirection: "column", gap: 24, scale: String(ring) }}>
          <div style={{ fontFamily: elite, fontSize: 34, color: "#9a8f80", textAlign: "center", letterSpacing: 4 }}>{app.toUpperCase()}</div>
          <div style={{ background: "#f1e8d2", borderRadius: 26, padding: "24px 26px", translate: `0 ${(1 - p) * -120}px`, opacity: p }}>
            <div style={{ fontFamily: elite, fontSize: 40, color: kind === "call" ? CRIMSON : INK, fontWeight: 700 }}>{from}</div>
            <div style={{ fontFamily: elite, fontSize: 38, color: "#222", marginTop: 10, lineHeight: 1.25 }}>{text}</div>
          </div>
          {kind === "review" ? (
            <div style={{ fontFamily: elite, fontSize: 64, color: CRIMSON, textAlign: "center", opacity: p }}>★★★★★</div>
          ) : null}
        </div>
      </AbsoluteFill>
    </Paper>
  );
};
