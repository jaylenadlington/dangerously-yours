import { Audio } from "@remotion/media";
import { useMemo } from "react";
import { interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Ep, LEAD, storyEnd, useEp } from "./model";

// Dangerously Yours engine: voiceover, ambience bed, story beds, one-shot effects and a
// panel slam on every cut. All levels and timings come from the episode's plan.json.

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// Ambience level per panel: louder on outdoor panels, muffled indoors.
const ambienceKeys = (ep: Ep) => {
  const amb = ep.info.sound.ambience;
  const keys: [number, number][] = [[0, 0]];
  if (!amb) return keys;
  // keyframe times must strictly increase; panels can arrive a fraction of a second apart
  const add = (t: number, v: number) => {
    const last = keys[keys.length - 1];
    if (t <= last[0] + 0.005) last[1] = v;
    else keys.push([t, v]);
  };
  for (const e of ep.events) {
    const outdoor = e.visual[0] === "img" && ep.outdoor.has(e.visual[1] as string);
    add(e.t - 0.2, keys[keys.length - 1][1]);
    add(e.t + 0.25, outdoor ? amb.outdoor : amb.indoor);
  }
  add(storyEnd(ep.info) - 2, keys[keys.length - 1][1]);
  add(storyEnd(ep.info), 0);
  return keys;
};

export const Sound: React.FC = () => {
  const { fps } = useVideoConfig();
  const ep = useEp();
  const { info, plan, events } = ep;
  const markers = new Set(info.sound.bed_markers);
  const sfx = (name: string) => staticFile(info.sfxFiles[name]);
  return (
    <>
      {info.clip ? (
        // a Short plays its slice of the episode voiceover, fading out on the cut
        <Audio
          name="Voiceover (clip)"
          src={staticFile(info.sound.voiceover)}
          trimBefore={Math.round(info.clip.audioStart * fps)}
          trimAfter={Math.round(info.clip.audioEnd * fps)}
          volume={(f) => interpolate(f / fps, [info.clip!.audioEnd - info.clip!.audioStart - 0.12, info.clip!.audioEnd - info.clip!.audioStart], [1, 0], clamp)}
        />
      ) : (
        <Audio name="Voiceover" src={staticFile(info.sound.voiceover)} />
      )}
      {info.sound.ambience && info.sfxFiles[info.sound.ambience.name] ? <AmbienceBed /> : null}
      {info.sound.beds.filter((b) => info.sfxFiles[b.name]).map((b) => (
        <StoryBed key={b.name} name={b.name} volume={b.volume} ranges={b.ranges} />
      ))}
      {plan.beats.flatMap((b, bi) =>
        b.sfx
          .filter((s) => !markers.has(s.name) && s.volume > 0 && info.sfxFiles[s.name]) // missing sounds are skipped until generated
          .map((s, k) => (
            <Sequence key={`${bi}-${k}`} name={`${s.name} @ ${b.text.split(" ")[s.word]}`} from={Math.max(0, Math.round((s.time - 0.1) * fps))}>
              <Audio src={sfx(s.name)} volume={s.volume} />
            </Sequence>
          )),
      )}
      {events
        .filter((e) => !(e.visual[0] === "g" && e.visual[1] === "title"))
        .map((e, i) => (
          <Sequence key={`slam-${i}`} name={`slam ${i}`} from={Math.max(0, Math.round((e.t - LEAD - 0.12 + 0.2) * fps))}>
            <Audio src={staticFile("dangerously-yours-library/sfx/panel-slam.mp3")} volume={e.layout === "inset" ? 0.28 : 0.4} />
          </Sequence>
        ))}
    </>
  );
};

const useSilenceGain = () => {
  const { info } = useEp();
  return (t: number) =>
    Math.min(
      1,
      ...info.sound.silence.map(([a, b]) => interpolate(t, [a - 0.15, a, b, b + 0.4], [1, 0, 0, 1], clamp)),
    );
};

const AmbienceBed: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ep = useEp();
  const keys = useMemo(() => ambienceKeys(ep), [ep]);
  const gain = useSilenceGain();
  const t = frame / fps;
  const v = interpolate(t, keys.map((k) => k[0]), keys.map((k) => k[1]), clamp);
  const amb = ep.info.sound.ambience!;
  return <Audio name={`Ambience (${amb.name})`} src={staticFile(ep.info.sfxFiles[amb.name])} loop volume={v * gain(t)} />;
};

const StoryBed: React.FC<{ name: string; volume: number; ranges: [number, number][] }> = ({ name, volume, ranges }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const { info } = useEp();
  const gain = useSilenceGain();
  const t = frame / fps;
  const on = Math.max(0, ...ranges.map(([a, b]) => interpolate(t, [a - 0.3, a + 0.5, b - 0.6, b], [0, 1, 1, 0], clamp)));
  return <Audio name={`Bed (${name})`} src={staticFile(info.sfxFiles[name])} loop volume={volume * on * gain(t)} />;
};
