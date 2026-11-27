/**
 * Note: When using the Node.JS APIs, the config file
 * doesn't apply. Instead, pass options directly to the APIs.
 *
 * All configuration options: https://remotion.dev/docs/config
 */

import { Config } from "@remotion/cli/config";

Config.setRspack(true);
Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);
Config.setDefaultPremountInSeconds(2);

// This cloud machine cannot download Remotion's browser (remotion.media is blocked),
// so use the Chromium pre-installed here. Its launcher script is set up for this
// machine's network proxy, which Google Fonts needs at render time.
Config.setBrowserExecutable("/opt/pw-browsers/chromium");
Config.setChromeMode("chrome-for-testing");
