import { loadFont } from "@remotion/google-fonts/Cinzel";
import { AbsoluteFill, Easing, interpolate, Sequence, useCurrentFrame, useVideoConfig } from "remotion";
import { PAGES, rand, SHOTS, ShotId, SoundDesign, useSeconds, TimeOffset } from "./shared";

// STYLE 2: Paper-cut shadow theatre.
// Everything is drawn in code: black paper silhouettes with a cut-paper drop
// shadow against deep indigo/teal skies, warm lit windows, one crimson accent.
// Scenes slide in like theatre flats; props move like puppets on rods.

const { fontFamily } = loadFont("normal", { weights: ["600", "700"], subsets: ["latin"] });

const INK = "#07080d";
const WARM = "#f6c56b";
const RED = "#c4232b";
const PAPER_SHADOW = "drop-shadow(7px 9px 0 rgba(0,0,0,0.38))";
const SLIDE = 0.38; // seconds for a flat to slide in

export const PaperShadowTheatre: React.FC = () => {
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: "#05060b" }}>
      {SHOTS.map((shot, i) => (
        <Sequence
          key={shot.id}
          name={`Flat ${i + 1}: ${shot.id}`}
          from={Math.round(Math.max(0, shot.start - (i === 0 ? 0 : SLIDE)) * fps)}
          durationInFrames={Math.round((shot.end - shot.start + (i === 0 ? 0 : SLIDE) + 0.05) * fps)}
        >
          <TimeOffset.Provider value={Math.round(Math.max(0, shot.start - (i === 0 ? 0 : SLIDE)) * fps) / fps}>
            <Flat id={shot.id} slide={i !== 0} fromLeft={i % 2 === 0} />
          </TimeOffset.Provider>
        </Sequence>
      ))}
      <PaperTexture />
      <TheatreFrame />
      <PaperCaptions />
      <SoundDesign transitionSfx="paper-slide.mp3" transitionVolume={0.5} />
    </AbsoluteFill>
  );
};

const Flat: React.FC<{ id: ShotId; slide: boolean; fromLeft: boolean }> = ({ id, slide, fromLeft }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inP = slide
    ? interpolate(frame, [0, SLIDE * fps], [0, 1], {
        extrapolateRight: "clamp",
        easing: Easing.bezier(0.2, 0.8, 0.2, 1),
      })
    : 1;
  return (
    <AbsoluteFill
      style={{
        translate: `${(1 - inP) * (fromLeft ? -105 : 105)}% 0%`,
        rotate: `${(1 - inP) * (fromLeft ? -2 : 2)}deg`,
        boxShadow: "0 0 60px rgba(0,0,0,0.8)",
      }}
    >
      <svg viewBox="0 0 1920 1080" width="100%" height="100%">
        {id === "inn" && <InnScene />}
        {id === "pass" && <PassScene />}
        {id === "desk" && <DeskScene />}
        {id === "wide" && <WideScene />}
        {id === "keys" && <KeysScene />}
        {id === "silas" && <SilasScene />}
      </svg>
    </AbsoluteFill>
  );
};

/* ---------- shared scenery ---------- */

const Sky: React.FC<{ top: string; bottom: string; glow?: string }> = ({ top, bottom, glow }) => (
  <>
    <defs>
      <linearGradient id={`sky-${top}`} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={top} />
        <stop offset="1" stopColor={bottom} />
      </linearGradient>
      {glow ? (
        <radialGradient id={`glow-${top}`} cx="0.5" cy="1" r="0.7">
          <stop offset="0" stopColor={glow} stopOpacity="0.55" />
          <stop offset="1" stopColor={glow} stopOpacity="0" />
        </radialGradient>
      ) : null}
    </defs>
    <rect width="1920" height="1080" fill={`url(#sky-${top})`} />
    {glow ? <rect width="1920" height="1080" fill={`url(#glow-${top})`} /> : null}
  </>
);

const ridge = (seed: number, baseY: number, amp: number, step: number) => {
  let d = `M -40 1080 L -40 ${baseY}`;
  for (let x = 0; x <= 1980; x += step) {
    const peak = x % (step * 2) === 0;
    const y = baseY - (peak ? amp * (0.55 + rand(seed + x) * 0.45) : amp * rand(seed + x * 3) * 0.35);
    d += ` L ${x} ${y.toFixed(0)}`;
  }
  return `${d} L 1980 1080 Z`;
};

const Mountains: React.FC<{ shift: number; scale?: number }> = ({ shift, scale = 1 }) => (
  <g>
    <path d={ridge(3, 640, 300 * scale, 160)} fill="#1b2747" opacity={0.85} transform={`translate(${shift * 0.3} 0)`} />
    <path d={ridge(9, 720, 260 * scale, 130)} fill="#101830" transform={`translate(${shift * 0.6} 0)`} />
    <path d={ridge(17, 820, 180 * scale, 110)} fill="#0a0e1c" transform={`translate(${shift} 0)`} />
  </g>
);

const Pine: React.FC<{ x: number; y: number; h: number; sway?: number }> = ({ x, y, h, sway = 0 }) => {
  const w = h * 0.42;
  return (
    <g transform={`translate(${x} ${y}) rotate(${sway})`} style={{ filter: PAPER_SHADOW }}>
      <rect x={-h * 0.03} y={-h * 0.12} width={h * 0.06} height={h * 0.12} fill={INK} />
      {[0, 1, 2, 3].map((k) => (
        <polygon
          key={k}
          points={`0,${-h + k * h * 0.2} ${-w * (0.45 + k * 0.18)},${-h * 0.55 + k * h * 0.2} ${w * (0.45 + k * 0.18)},${-h * 0.55 + k * h * 0.2}`}
          fill={INK}
        />
      ))}
    </g>
  );
};

const SnowDots: React.FC<{ count: number; wind?: number }> = ({ count, wind = 40 }) => {
  const t = useSeconds();
  return (
    <g>
      {new Array(count).fill(0).map((_, i) => {
        const speed = 60 + rand(i + 3) * 110;
        const r = 1.5 + rand(i * 7) * 3.5;
        const y = ((rand(i * 13) * 1150 + t * speed) % 1150) - 40;
        const x = (((rand(i * 29) * 2000 + t * wind + Math.sin(t * 1.3 + i) * 18) % 2000) + 2000) % 2000 - 40;
        return <circle key={i} cx={x} cy={y} r={r} fill="#e9eef7" opacity={0.85} />;
      })}
    </g>
  );
};

const Ground: React.FC<{ y: number }> = ({ y }) => (
  <g style={{ filter: PAPER_SHADOW }}>
    <path d={`M -40 ${y} Q 480 ${y - 40} 960 ${y} T 1960 ${y - 10} L 1960 1080 L -40 1080 Z`} fill={INK} />
    <path d={`M -40 ${y} Q 480 ${y - 40} 960 ${y} T 1960 ${y - 10}`} stroke="#cfd6e4" strokeWidth={5} fill="none" opacity={0.7} />
  </g>
);

/* ---------- 1: the inn at 4:12 ---------- */

const InnScene: React.FC = () => {
  const t = useSeconds();
  const handP = interpolate(t, [0.9, 1.6], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.3, 1.4, 0.5, 1),
  });
  const windowFlicker = 0.85 + 0.15 * Math.sin(t * 11);
  return (
    <g>
      <Sky top="#151a3b" bottom="#4a3a4c" glow="#d07a3a" />
      <Mountains shift={interpolate(t, [0, 3.7], [0, -40])} />
      <Pine x={250} y={900} h={420} sway={Math.sin(t * 1.5) * 1.5} />
      <Pine x={420} y={930} h={300} sway={Math.sin(t * 1.7 + 1) * 1.5} />
      <Pine x={1640} y={920} h={380} sway={Math.sin(t * 1.4 + 2) * 1.5} />
      <g transform={`translate(0 ${interpolate(t, [0, 0.8], [30, 0], { extrapolateRight: "clamp" })})`} style={{ filter: PAPER_SHADOW }}>
        <rect x={1060} y={300} width={56} height={140} fill={INK} />
        <polygon points="640,520 960,300 1280,520" fill={INK} />
        <rect x={700} y={515} width={520} height={360} fill={INK} />
        <polygon points="600,640 760,560 920,640" fill={INK} />
        {[0, 1, 2].map((r) =>
          [0, 1, 2, 3].map((c) => (
            <rect
              key={`${r}-${c}`}
              x={745 + c * 120}
              y={560 + r * 100}
              width={56}
              height={62}
              fill={WARM}
              opacity={(r + c) % 3 === 1 ? 0.25 : windowFlicker}
            />
          )),
        )}
        <rect x={925} y={790} width={70} height={85} fill="#2a1a12" />
      </g>
      <Ground y={880} />
      {/* cut-paper clock */}
      <g transform="translate(1620 230)" style={{ filter: PAPER_SHADOW }} opacity={interpolate(t, [0.2, 0.6], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })}>
        <circle r={128} fill={INK} />
        <circle r={110} fill="#efe6d2" />
        {new Array(12).fill(0).map((_, i) => (
          <rect key={i} x={-4} y={-102} width={8} height={18} fill={INK} transform={`rotate(${i * 30})`} />
        ))}
        <rect x={-6} y={-62} width={12} height={62} rx={5} fill={INK} transform={`rotate(${126 * handP})`} />
        <rect x={-4} y={-92} width={8} height={92} rx={4} fill={RED} transform={`rotate(${72 * handP + 360 * (1 - handP)})`} />
        <circle r={10} fill={INK} />
      </g>
      <SnowDots count={130} wind={60} />
    </g>
  );
};

/* ---------- 2: the pass closes ---------- */

const PassScene: React.FC = () => {
  const t = useSeconds();
  const drop = interpolate(t, [5.05, 5.4], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.5, 0, 0.6, 1.5),
  });
  const armAngle = -78 + 78 * drop;
  const lantern = 0.6 + 0.4 * Math.abs(Math.sin(t * 4));
  return (
    <g>
      <Sky top="#0d1230" bottom="#2b3d5c" />
      <Mountains shift={interpolate(t, [3, 6.3], [30, -30])} scale={1.15} />
      <path d="M 945 660 L 975 660 C 1010 720, 1130 760, 1120 830 C 1110 900, 980 930, 1010 1080 L 760 1080 C 760 930, 1010 890, 1020 830 C 1030 770, 950 720, 945 660 Z" fill="#8f9bb2" opacity={0.75} />
      <Pine x={300} y={980} h={480} />
      <Pine x={1600} y={960} h={420} />
      <Pine x={1760} y={1000} h={300} />
      <g style={{ filter: PAPER_SHADOW }}>
        <rect x={700} y={700} width={36} height={260} fill={INK} />
        <g transform={`translate(718 730) rotate(${armAngle})`}>
          <rect x={0} y={-20} width={560} height={40} fill={INK} />
          {[0, 1, 2, 3, 4, 5].map((k) => (
            <polygon key={k} points={`${40 + k * 90},-20 ${80 + k * 90},-20 ${50 + k * 90},20 ${10 + k * 90},20`} fill={RED} />
          ))}
        </g>
        <circle cx={718} cy={680} r={22} fill={RED} opacity={lantern} />
        <circle cx={718} cy={680} r={60} fill={RED} opacity={0.18 * lantern} />
      </g>
      <Ground y={970} />
      <SnowDots count={170} wind={140} />
    </g>
  );
};

/* ---------- 3: you, alone at the front desk ---------- */

const DeskScene: React.FC = () => {
  const t = useSeconds();
  const flicker = 0.8 + 0.12 * Math.sin(t * 9) + 0.08 * Math.sin(t * 23);
  const ring = interpolate(t, [8.05, 8.9], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const breathe = Math.sin(t * 1.6) * 4;
  return (
    <g>
      <rect width="1920" height="1080" fill="#1c120e" />
      {[0, 1, 2, 3, 4, 5, 6].map((k) => (
        <rect key={k} x={k * 290 - 20} y={0} width={8} height={1080} fill="#120b08" />
      ))}
      {/* window with snow outside */}
      <g>
        <rect x={180} y={180} width={360} height={440} fill="#1e3557" />
        <svg x={180} y={180} width={360} height={440} viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice">
          <SnowDots count={60} wind={90} />
        </svg>
        <rect x={180} y={180} width={360} height={440} fill="none" stroke={INK} strokeWidth={26} />
        <rect x={352} y={180} width={16} height={440} fill={INK} />
        <rect x={180} y={392} width={360} height={16} fill={INK} />
      </g>
      {/* lamp glow */}
      <defs>
        <radialGradient id="lampglow" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor={WARM} stopOpacity={0.55 * flicker} />
          <stop offset="1" stopColor={WARM} stopOpacity="0" />
        </radialGradient>
      </defs>
      <circle cx={1470} cy={620} r={420} fill="url(#lampglow)" />
      {/* you, from behind */}
      <g style={{ filter: `${PAPER_SHADOW} drop-shadow(-4px 0 0 rgba(246,197,107,0.55))` }} transform={`translate(0 ${breathe})`}>
        <circle cx={900} cy={395} r={34} fill={INK} />
        <ellipse cx={900} cy={470} rx={62} ry={72} fill={INK} />
        <rect x={880} y={530} width={40} height={50} fill={INK} />
        <path d="M 760 760 C 770 620, 820 575, 900 570 C 980 575, 1030 620, 1040 760 Z" fill={INK} />
      </g>
      {/* desk, lamp, bell */}
      <g style={{ filter: PAPER_SHADOW }}>
        <rect x={-20} y={740} width={1960} height={360} fill={INK} />
        <rect x={-20} y={730} width={1960} height={22} fill="#2b1b13" />
        <rect x={1455} y={560} width={14} height={175} fill={INK} />
        <path d="M 1380 570 L 1545 570 L 1505 500 L 1420 500 Z" fill="#14321f" />
        <rect x={1420} y={724} width={84} height={14} fill={INK} />
        <path d="M 1150 730 C 1150 690, 1230 690, 1230 730 Z" fill="#b8892f" />
        <rect x={1186} y={680} width={8} height={14} fill="#b8892f" />
      </g>
      {/* the bell's ring */}
      {[0, 1, 2].map((k) => (
        <circle
          key={k}
          cx={1190}
          cy={705}
          r={40 + ring * 140 + k * 35}
          fill="none"
          stroke={WARM}
          strokeWidth={4}
          opacity={ring > 0 && ring < 1 ? (1 - ring) * (0.7 - k * 0.2) : 0}
        />
      ))}
    </g>
  );
};

/* ---------- 4: ninety miles from anywhere ---------- */

const WideScene: React.FC = () => {
  const t = useSeconds();
  const zoom = interpolate(t, [9.7, 12.3], [2.2, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.2, 0.6, 0.3, 1),
  });
  return (
    <g>
      <Sky top="#05081a" bottom="#1b2c4a" />
      {new Array(80).fill(0).map((_, i) => (
        <circle key={i} cx={rand(i * 5) * 1920} cy={rand(i * 9) * 450} r={1 + rand(i) * 1.6} fill="#e9eef7" opacity={0.4 + 0.5 * Math.abs(Math.sin(t * 2 + i))} />
      ))}
      <circle cx={1480} cy={190} r={70} fill="#efe6d2" />
      <g transform={`translate(960 860) scale(${zoom}) translate(-960 -860)`}>
        <path d={ridge(41, 600, 380, 150)} fill="#17223f" />
        <path d={ridge(55, 760, 300, 120)} fill="#0e1529" />
        <path d="M -40 890 Q 960 860 1960 900 L 1960 1080 L -40 1080 Z" fill={INK} />
        <circle cx={960} cy={858} r={46} fill={WARM} opacity={0.22} />
        <g style={{ filter: PAPER_SHADOW }}>
          <rect x={968} y={818} width={8} height={18} fill={INK} />
          <polygon points="926,850 960,822 994,850" fill={INK} />
          <rect x={932} y={848} width={56} height={30} fill={INK} />
          <rect x={942} y={856} width={10} height={10} fill={WARM} />
          <rect x={966} y={856} width={10} height={10} fill={WARM} opacity={0.4} />
        </g>
      </g>
      <SnowDots count={110} wind={70} />
    </g>
  );
};

/* ---------- 5: one guest left ---------- */

const KeysScene: React.FC = () => {
  const t = useSeconds();
  const jingle = interpolate(t, [12.5, 13.3, 14.2], [0, 1, 0.3], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const push = interpolate(t, [11.8, 14.3], [1, 1.12], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <g transform={`translate(960 540) scale(${push}) translate(-960 -540)`}>
      <rect width="1920" height="1080" fill="#1a110d" />
      <rect x={430} y={150} width={1060} height={780} fill="#24170f" style={{ filter: PAPER_SHADOW }} />
      <rect x={430} y={150} width={1060} height={780} fill="none" stroke={INK} strokeWidth={22} />
      {[0, 1, 2].map((r) =>
        [0, 1, 2, 3, 4, 5, 6].map((c) => {
          const cx = 540 + c * 140;
          const cy = 220 + r * 240;
          const empty = r === 1 && c === 3;
          const swing = Math.sin(t * 5 + r * 1.7 + c) * 6 * jingle + Math.sin(t * 1.3 + c) * 1.5;
          return (
            <g key={`${r}-${c}`}>
              <circle cx={cx} cy={cy} r={8} fill={empty ? RED : "#6a4a26"} />
              {empty ? (
                <circle cx={cx} cy={cy} r={34} fill={RED} opacity={0.25 + 0.15 * Math.sin(t * 5)} />
              ) : (
                <g transform={`translate(${cx} ${cy}) rotate(${swing})`} style={{ filter: PAPER_SHADOW }}>
                  <circle cx={0} cy={34} r={22} fill="none" stroke={INK} strokeWidth={10} />
                  <rect x={-5} y={54} width={10} height={100} fill={INK} />
                  <rect x={5} y={128} width={22} height={10} fill={INK} />
                  <rect x={5} y={144} width={16} height={10} fill={INK} />
                  <rect x={-40} y={74} width={30} height={46} rx={6} fill="#d9cdb0" />
                </g>
              )}
            </g>
          );
        }),
      )}
    </g>
  );
};

/* ---------- 6: Room 9. Silas Vane. ---------- */

const SilasScene: React.FC = () => {
  const t = useSeconds();
  const rise = interpolate(t, [15.1, 15.9], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.3, 0, 0.2, 1),
  });
  const eyes = interpolate(t, [15.9, 16.2], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const nine = interpolate(t, [14.6, 14.9], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <g>
      <rect width="1920" height="1080" fill="#111523" />
      {/* hallway in perspective */}
      <polygon points="0,0 760,330 760,760 0,1080" fill="#0b0d16" />
      <polygon points="1920,0 1160,330 1160,760 1920,1080" fill="#0b0d16" />
      <polygon points="0,1080 760,760 1160,760 1920,1080" fill="#1a1410" />
      {/* arched window at the end, cold moonlight */}
      <path d="M 860 640 L 860 470 Q 960 360 1060 470 L 1060 640 Z" fill="#5c7fb8" />
      <circle cx={960} cy={560} r={260} fill="#5c7fb8" opacity={0.15} />
      {/* stairs */}
      {[0, 1, 2, 3, 4].map((k) => (
        <rect key={k} x={800 + k * 6} y={700 + k * 14} width={320 - k * 12} height={10} fill={INK} />
      ))}
      {/* Silas rises into view at the top of the stairs */}
      <svg x={0} y={0} width={1920} height={760} viewBox="0 0 1920 760">
        <g transform={`translate(0 ${rise * 380})`} style={{ filter: PAPER_SHADOW }}>
          <ellipse cx={960} cy={455} rx={34} ry={42} fill={INK} />
          <path d="M 926 445 C 900 520, 905 560, 918 600 L 1002 600 C 1015 560, 1020 520, 994 445 Z" fill={INK} />
          <path d="M 900 510 C 880 600, 860 700, 850 780 L 1070 780 C 1060 700, 1040 600, 1020 510 Z" fill={INK} />
          <circle cx={948} cy={455} r={3.5} fill={RED} opacity={eyes} />
          <circle cx={972} cy={455} r={3.5} fill={RED} opacity={eyes} />
        </g>
      </svg>
      {/* foreground door with the room number */}
      <g style={{ filter: PAPER_SHADOW }}>
        <polygon points="0,90 380,250 380,960 0,1080" fill={INK} />
        <polygon points="70,190 330,290 330,900 70,990" fill="#140c08" />
        <circle cx={300} cy={620} r={14} fill="#b8892f" />
        <g opacity={0.35 + 0.65 * nine}>
          <rect x={150} y={360} width={110} height={130} rx={10} fill={RED} />
          <text x={205} y={458} textAnchor="middle" fontSize={96} fontFamily={fontFamily} fontWeight={700} fill="#f1e4c6">
            9
          </text>
        </g>
      </g>
    </g>
  );
};

/* ---------- frame, texture, captions ---------- */

const PaperTexture: React.FC = () => (
  <AbsoluteFill style={{ mixBlendMode: "overlay", opacity: 0.35, pointerEvents: "none" }}>
    <svg width="100%" height="100%">
      <filter id="fibres">
        <feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="4" seed="9" />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width="100%" height="100%" filter="url(#fibres)" />
    </svg>
  </AbsoluteFill>
);

// A thin dark proscenium so it reads as a little stage.
const TheatreFrame: React.FC = () => (
  <AbsoluteFill style={{ boxShadow: "inset 0 0 0 26px #05060b, inset 0 0 140px 40px rgba(0,0,0,0.75)", pointerEvents: "none" }} />
);

const PaperCaptions: React.FC = () => {
  const t = useSeconds();
  const idx = Math.max(0, SHOTS.findIndex((s) => t >= s.start && t < s.end));
  const page = PAGES[idx];
  const shot = SHOTS[idx];
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 70 }}>
      <div
        style={{
          fontFamily,
          fontWeight: 700,
          fontSize: 50,
          letterSpacing: 3,
          textTransform: "uppercase",
          color: "#efe3c6",
          background: "#07080d",
          padding: "18px 46px 20px",
          maxWidth: 1600,
          textAlign: "center",
          clipPath: "polygon(1% 8%, 99% 0%, 100% 92%, 0% 100%)",
          boxShadow: "7px 9px 0 rgba(0,0,0,0.4)",
          opacity: interpolate(t, [shot.start, shot.start + 0.2, shot.end - 0.1, shot.end], [0, 1, 1, 0], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          }),
        }}
      >
        {page.map((w, i) => {
          const p = interpolate(t, [w.start - 0.06, w.start + 0.12], [0, 1], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
            easing: Easing.bezier(0.3, 1.6, 0.5, 1),
          });
          return (
            <span
              key={i}
              style={{
                display: "inline-block",
                marginRight: 18,
                color: w.accent ? "#e2463e" : undefined,
                opacity: p,
                translate: `0px ${(1 - p) * 26}px`,
                rotate: `${(1 - p) * (i % 2 ? 6 : -6)}deg`,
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
