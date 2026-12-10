import { createContext, useContext } from "react";

// Dangerously Yours engine: data model. Each episode's plan.json is produced by
// dangerously-yours-tools/epN_plan.py (via planlib.py) from the whisperX word timings.

export type Visual = [string, string, unknown];
export type Word = { word: string; start: number; end: number };
export type Fx =
  | { kind: "dark"; word: number; amount?: number }
  | { kind: "breath" }
  | { kind: "frost"; word: number }
  | { kind: "vignette" }
  | { kind: "glow"; x: number; y: number }
  | { kind: "heartbeat"; word: number }
  | { kind: "warm" }
  | { kind: "flashback" }
  | { kind: "shiver"; amp: number };
export type Beat = {
  sentence: number;
  text: string;
  start: number;
  end: number;
  visual: Visual;
  layout: string | null;
  accent: string[];
  note: string | null;
  fx: Fx[];
  cuts: { word: number; time: number; visual: Visual; mode: string }[];
  sfx: { word: number; time: number; name: string; volume: number }[];
  words: Word[];
};
// bg/color/border default to the crimson room-number plate; pass bg "transparent" for engraved text on brass etc.
export type Plate = { left: number; top: number; w: number; h: number; text: string; size?: number; bg?: string; color?: string; border?: boolean; spacing?: number };
export type EpisodeInfo = {
  id: string;
  title: string;
  duration: number;
  outdoor: string[];
  snow: string[];
  plates: Record<string, Plate[]>;
  sound: {
    voiceover: string;
    ambience: { name: string; outdoor: number; indoor: number } | null;
    beds: { name: string; volume: number; ranges: [number, number][] }[];
    silence: [number, number][];
    bed_markers: string[];
  };
  imageFiles: Record<string, string>;
  sfxFiles: Record<string, string>;
  // closing hold for YouTube's end-screen elements (episodes only)
  endscreen?: { seconds: number; prompt: string };
  // set on Shorts: the slice of the episode voiceover to play, and the end card
  clip?: { audioStart: number; audioEnd: number; endCard: string; episodeTitle: string; hook?: string };
};
export type Plan = { episode: EpisodeInfo; beats: Beat[] };

export const FPS = 30;
export const LEAD = 0.16; // panels start this early so the slam lands on the word

export type Layout = "full" | "wide" | "inset" | "reveal" | "title" | "graphic";
export type PanelEvent = { t: number; visual: Visual; layout: Layout; beat: number; main: boolean; index: number };

const layoutFor = (v: Visual, l: string | null | undefined): Layout => {
  if (v[0] === "g" && v[1] === "title") return "title";
  if (l === "wide" || l === "reveal" || l === "inset") return l;
  if (v[0] === "g" && ["clock", "thermo", "tally", "year", "calendar", "onair"].includes(v[1])) return "graphic";
  return "full";
};

export const buildEvents = (plan: Plan): PanelEvent[] => {
  const ev: Omit<PanelEvent, "index">[] = [];
  plan.beats.forEach((b, bi) => {
    ev.push({ t: b.start, visual: b.visual, layout: layoutFor(b.visual, b.layout), beat: bi, main: true });
    for (const c of b.cuts) {
      const l = c.mode === "inset" ? (c.visual[0] === "g" ? "graphic" : "inset") : c.mode === "wide" ? "wide" : "full";
      ev.push({ t: c.time, visual: c.visual, layout: l as Layout, beat: bi, main: false });
    }
  });
  ev.sort((a, b) => a.t - b.t);
  return ev.map((e, index) => ({ ...e, index }));
};

export const durationInFrames = (plan: Plan) => Math.ceil(plan.episode.duration * FPS);

// Everything a component needs about the current episode.
export type Ep = {
  plan: Plan;
  info: EpisodeInfo;
  events: PanelEvent[];
  outdoor: Set<string>;
  snow: Set<string>;
};
export const makeEp = (plan: Plan): Ep => ({
  plan,
  info: plan.episode,
  events: buildEvents(plan),
  outdoor: new Set(plan.episode.outdoor),
  snow: new Set(plan.episode.snow),
});
export const EpContext = createContext<Ep | null>(null);
export const useEp = (): Ep => {
  const ep = useContext(EpContext);
  if (!ep) throw new Error("useEp() outside an episode");
  return ep;
};

// When the story (voice, ambience) ends, before any end-screen hold.
export const storyEnd = (info: EpisodeInfo) => info.duration - (info.clip ? 0 : info.endscreen?.seconds ?? 0);
