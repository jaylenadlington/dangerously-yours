import { AbsoluteFill, Img, staticFile } from "remotion";
import { CREAM, CRIMSON, elite, INK } from "./graphics";

// Dangerously Yours thumbnail (1280x720): ink-noir art full-bleed, a dark fade on the text side,
// and 2-3 short lines of title text drawn in code (image models can't be trusted with lettering).
// Rules: suggestive, never sexual; 3-5 words; one crimson line; legible at phone size.
export type ThumbLine = { text: string; color?: "cream" | "crimson"; size?: number };
export type ThumbSpec = {
  id: string; // composition id, e.g. dangerously-yours-ep1-thumbnail
  image: string; // path under public/
  focus?: [number, number]; // object-position, 0..1
  zoom?: number;
  side?: "left" | "right"; // where the text sits
  lines: ThumbLine[];
};

export const Thumbnail: React.FC<{ spec: ThumbSpec }> = ({ spec }) => {
  const [fx, fy] = spec.focus ?? [0.5, 0.5];
  const left = (spec.side ?? "left") === "left";
  return (
    <AbsoluteFill style={{ background: INK, overflow: "hidden" }}>
      <AbsoluteFill style={{ scale: String(spec.zoom ?? 1), transformOrigin: `${fx * 100}% ${fy * 100}%` }}>
        <Img src={staticFile(spec.image)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: `${fx * 100}% ${fy * 100}%` }} />
      </AbsoluteFill>
      <AbsoluteFill
        style={{
          background: `linear-gradient(${left ? "90deg" : "270deg"}, rgba(11,11,11,0.92) 0%, rgba(11,11,11,0.75) 30%, rgba(11,11,11,0) 58%)`,
        }}
      />
      <AbsoluteFill
        style={{
          opacity: 0.16,
          mixBlendMode: "multiply",
          backgroundImage: "radial-gradient(circle, #000 1.4px, transparent 1.8px)",
          backgroundSize: "7px 7px",
        }}
      />
      <AbsoluteFill
        style={{
          justifyContent: "center",
          alignItems: left ? "flex-start" : "flex-end",
          padding: left ? "0 0 0 56px" : "0 56px 0 0",
        }}
      >
        {spec.lines.map((l, i) => (
          <div
            key={i}
            style={{
              fontFamily: elite,
              fontSize: l.size ?? 112,
              lineHeight: 1.02,
              color: l.color === "crimson" ? CRIMSON : CREAM,
              WebkitTextStroke: `10px ${INK}`,
              paintOrder: "stroke fill",
              textShadow: `6px 6px 0 ${INK}`,
              textAlign: left ? "left" : "right",
              maxWidth: 760,
              rotate: i % 2 ? "1deg" : "-1.5deg",
            }}
          >
            {l.text}
          </div>
        ))}
      </AbsoluteFill>
      {/* comic-panel border */}
      <AbsoluteFill style={{ border: `10px solid ${INK}`, outline: `5px solid ${CREAM}`, outlineOffset: -15 }} />
    </AbsoluteFill>
  );
};
