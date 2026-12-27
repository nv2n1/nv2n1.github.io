---
title: "SDL_HINT_JOYSTICK_HIDAPI_STEAM(3)"
name: "sdl_hint_joystick_hidapi_steam"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_hidapi_steam/"
description: "SDL_HINT_JOYSTICK_HIDAPI_STEAM – A variable controlling whether the HIDAPI driver for Bluetooth Steam Controllers should be used."
---

<p>SDL_HINT_JOYSTICK_HIDAPI_STEAM – A variable controlling whether the HIDAPI driver for Bluetooth Steam Controllers should be used.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HIDAPI_STEAM "SDL_JOYSTICK_HIDAPI_STEAM"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: HIDAPI driver is not used. (default)</p>
<p>• &quot;1&quot;: HIDAPI driver is used for Steam Controllers, which requires Bluetooth access and may prompt the user for permission on iOS and Android.</p>
<p>This hint should be set before initializing joysticks and gamepads.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
