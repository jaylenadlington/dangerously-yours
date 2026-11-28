import { Composition, Folder } from "remotion";
import { MyComposition } from "./Composition";
import { EPISODES } from "./dangerously-yours/episodes";
import { SHORTS, THUMBNAILS } from "./dangerously-yours/extras.generated";
import { Avatar, ChannelBanner, Watermark } from "./dangerously-yours/engine/Branding";
import { InkNoirComic } from "./dangerously-yours/ep1-tests/InkNoirComic";
import { PaintedStorybook } from "./dangerously-yours/ep1-tests/PaintedStorybook";
import { PaperShadowTheatre } from "./dangerously-yours/ep1-tests/PaperShadowTheatre";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <MyComposition />
      <Folder name="dangerously-yours">
        {EPISODES.map((e) => (
          <Composition key={e.id} id={e.id} component={e.Component} durationInFrames={e.durationInFrames} fps={30} width={1920} height={1080} />
        ))}
      </Folder>
      <Folder name="dangerously-yours-shorts">
        {SHORTS.map((e) => (
          <Composition key={e.id} id={e.id} component={e.Component} durationInFrames={e.durationInFrames} fps={30} width={1080} height={1920} />
        ))}
      </Folder>
      <Folder name="dangerously-yours-channel">
        <Composition id="dangerously-yours-banner" component={ChannelBanner} durationInFrames={1} fps={30} width={2560} height={1440} />
        <Composition id="dangerously-yours-avatar" component={Avatar} durationInFrames={1} fps={30} width={800} height={800} />
        <Composition id="dangerously-yours-watermark" component={Watermark} durationInFrames={1} fps={30} width={150} height={150} />
      </Folder>
      <Folder name="dangerously-yours-thumbnails">
        {THUMBNAILS.map((e) => (
          <Composition key={e.id} id={e.id} component={e.Component} durationInFrames={1} fps={30} width={1280} height={720} />
        ))}
      </Folder>
      <Folder name="dangerously-yours-ep1-tests">
        <Composition
          id="dangerously-yours-ep1-test1-painted"
          component={PaintedStorybook}
          durationInFrames={495}
          fps={30}
          width={1920}
          height={1080}
        />
        <Composition
          id="dangerously-yours-ep1-test2-papercut"
          component={PaperShadowTheatre}
          durationInFrames={495}
          fps={30}
          width={1920}
          height={1080}
        />
        <Composition
          id="dangerously-yours-ep1-test3-inknoir"
          component={InkNoirComic}
          durationInFrames={495}
          fps={30}
          width={1920}
          height={1080}
        />
      </Folder>
    </>
  );
};
