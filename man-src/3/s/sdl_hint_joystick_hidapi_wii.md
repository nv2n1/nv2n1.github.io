---
title: "SDL_HINT_JOYSTICK_HIDAPI_WII(3)"
name: "sdl_hint_joystick_hidapi_wii"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_hidapi_wii/"
description: "SDL_HINT_JOYSTICK_HIDAPI_WII – A variable controlling whether the HIDAPI driver for Nintendo Wii and Wii U controllers should be used."
---

<p>SDL_HINT_JOYSTICK_HIDAPI_WII – A variable controlling whether the HIDAPI driver for Nintendo Wii and Wii U controllers should be used.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HIDAPI_WII "SDL_JOYSTICK_HIDAPI_WII"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: HIDAPI driver is not used.</p>
<p>• &quot;1&quot;: HIDAPI driver is used.</p>
<p>This driver doesn't work with the dolphinbar, so the default is false for now.</p>
<p>This hint should be set before initializing joysticks and gamepads.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
