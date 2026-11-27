import { Audio } from "@remotion/media";
import { createContext, useContext } from "react";
import { interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";

// Dangerously Yours, Ep 1: style tests. Shared timing, captions and sound design.
// All three test clips use the same 6 shots, cut to the voiceover (first 16.5 s).

export const FPS = 30;
export const DURATION_SECONDS = 16.5;
export const ASSET_DIR = "dangerously-yours-ep1-tests";

export type ShotId = "inn" | "pass" | "desk" | "wide" | "keys" | "silas";

export const SHOTS: { id: ShotId; start: number; end: number }[] = [
  { id: "inn", start: 0, end: 3.3 },
  { id: "pass", start: 3.3, end: 6.2 },
  { id: "desk", start: 6.2, end: 10.0 },
  { id: "wide", start: 10.0, end: 12.2 },
  { id: "keys", start: 12.2, end: 14.2 },
  { id: "silas", start: 14.2, end: 16.5 },
];

export type Word = { text: string; start: number; end: number; accent?: boolean };

// Word timings from whisperX, spelled as in the script. One caption page per shot.
export const PAGES: Word[][] = [
  [
    { text: "The", start: 0.15, end: 0.25 },
    { text: "snow", start: 0.33, end: 0.63 },
    { text: "starts", start: 0.73, end: 1.07 },
    { text: "at", start: 1.13, end: 1.21 },
    { text: "4:12", start: 1.33, end: 1.93, accent: true },
    { text: "in", start: 1.97, end: 2.03 },
    { text: "the", start: 2.07, end: 2.15 },
    { text: "afternoon.", start: 2.23, end: 2.77 },
  ],
  [
    { text: "By", start: 3.41, end: 3.55 },
    { text: "six,", start: 3.79, end: 3.99 },
    { text: "the", start: 4.35, end: 4.45 },
    { text: "mountain", start: 4.49, end: 4.77 },
    { text: "pass", start: 4.81, end: 5.09 },
    { text: "is", start: 5.13, end: 5.23 },
    { text: "closed.", start: 5.33, end: 5.81, accent: true },
  ],
  [
    { text: "You're", start: 6.33, end: 6.54 },
    { text: "the", start: 6.58, end: 6.67 },
    { text: "only", start: 6.83, end: 7.05, accent: true },
    { text: "one", start: 7.2, end: 7.32 },
    { text: "working", start: 7.38, end: 7.72 },
    { text: "the", start: 7.76, end: 7.84 },
    { text: "front", start: 7.88, end: 8.12 },
    { text: "desk", start: 8.16, end: 8.46 },
    { text: "of", start: 8.52, end: 8.58 },
    { text: "the", start: 8.62, end: 8.7 },
    { text: "Larkspur", start: 8.74, end: 9.26 },
    { text: "Inn,", start: 9.38, end: 9.54 },
  ],
  [
    { text: "ninety", start: 10.14, end: 10.42, accent: true },
    { text: "miles", start: 10.48, end: 10.82 },
    { text: "from", start: 10.9, end: 11.04 },
    { text: "anywhere.", start: 11.26, end: 11.74 },
  ],
  [
    { text: "And", start: 12.32, end: 12.4 },
    { text: "there's", start: 12.42, end: 12.64 },
    { text: "one", start: 12.86, end: 13.0, accent: true },
    { text: "guest", start: 13.06, end: 13.36 },
    { text: "left.", start: 13.44, end: 13.76 },
  ],
  [
    { text: "Room", start: 14.3, end: 14.52, accent: true },
    { text: "9.", start: 14.76, end: 14.92, accent: true },
    { text: "Silas", start: 15.44, end: 15.86, accent: true },
    { text: "Vane.", start: 15.92, end: 16.22, accent: true },
  ],
];

export const asset = (p: string) => staticFile(`${ASSET_DIR}/${p}`);

// Inside a <Sequence>, frames restart at 0. Each shot provides its start time
// here so scene animations can be written against clip time (e.g. "5.05 s").
export const TimeOffset = createContext(0);

// Seconds elapsed in the whole clip, from inside any component.
export const useSeconds = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return frame / fps + useContext(TimeOffset);
};

// Progress 0..1 through a shot, with an optional pre-roll for overlap transitions.
export const shotProgress = (t: number, start: number, end: number) =>
  interpolate(t, [start, end], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

/**
 * Voiceover, blizzard bed and the event sound effects shared by all styles,
 * plus one transition sound on every cut (different per style).
 */
export const SoundDesign: React.FC<{ transitionSfx: string; transitionVolume: number }> = ({
  transitionSfx,
  transitionVolume,
}) => {
  const { fps } = useVideoConfig();
  return (
    <>
      <Audio name="Voiceover" src={asset("vo-first16.mp3")} volume={1} />
      <WindBed />
      <Sequence name="Clock ticks + chime (4:12)" from={Math.round(0.3 * fps)}>
        <Audio src={asset("sfx/clock.mp3")} volume={0.32} />
      </Sequence>
      <Sequence name="Barrier clangs shut (closed)" from={Math.round(5.15 * fps)}>
        <Audio src={asset("sfx/barrier.mp3")} volume={0.45} />
      </Sequence>
      <Sequence name="Desk bell (front desk)" from={Math.round(8.05 * fps)}>
        <Audio src={asset("sfx/bell.mp3")} volume={0.3} />
      </Sequence>
      <Sequence name="Valley gust (ninety miles)" from={Math.round(9.9 * fps)}>
        <Audio src={asset("sfx/gust.mp3")} volume={0.5} />
      </Sequence>
      <Sequence name="Keys jingle (one guest left)" from={Math.round(12.5 * fps)}>
        <Audio src={asset("sfx/keys.mp3")} volume={0.4} />
      </Sequence>
      <Sequence name="Floorboard creak + drone (Silas)" from={Math.round(14.25 * fps)}>
        <Audio src={asset("sfx/creak-drone.mp3")} volume={0.55} />
      </Sequence>
      {SHOTS.slice(1).map((s) => (
        <Sequence key={s.id} name={`Cut to ${s.id}`} from={Math.round((s.start - 0.12) * fps)}>
          <Audio src={asset(`sfx/${transitionSfx}`)} volume={transitionVolume} />
        </Sequence>
      ))}
    </>
  );
};

const WindBed: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <Audio
      name="Blizzard bed"
      src={asset("sfx/wind.mp3")}
      volume={interpolate(
        frame,
        [0, 0.8 * fps, 6.2 * fps, 6.6 * fps, 10 * fps, 10.3 * fps, 12.2 * fps, 12.5 * fps, 16 * fps, 16.5 * fps],
        // louder outside, muffled indoors (desk, keys, hallway)
        [0, 0.28, 0.28, 0.1, 0.1, 0.3, 0.3, 0.08, 0.08, 0],
        { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
      )}
    />
  );
};

// Deterministic pseudo-random helper (same on every render).
export const rand = (seed: number) => {
  const x = Math.sin(seed * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};
