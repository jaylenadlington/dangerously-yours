import { Episode } from "./engine/Episode";
import { durationInFrames, Plan } from "./engine/model";
import ep1Plan from "./ep1/plan.json";
import ep3Plan from "./ep3/plan.json";
import ep2Plan from "./ep2/plan.json";

// Every finished or in-progress episode. To add one: generate src/dangerously-yours/epN/plan.json
// with dangerously-yours-tools/epN_plan.py, import it here and add a line below.
const PLANS: Plan[] = [ep1Plan as unknown as Plan, ep2Plan as unknown as Plan, ep3Plan as unknown as Plan];

export const EPISODES = PLANS.map((plan) => ({
  id: plan.episode.id,
  title: plan.episode.title,
  durationInFrames: durationInFrames(plan),
  // a module-level component per episode, so Studio doesn't serialise the whole plan as props
  Component: () => <Episode plan={plan} />,
}));
