---
title: "SDL_HINT_JOYSTICK_HIDAPI_GIP(3)"
name: "sdl_hint_joystick_hidapi_gip"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_hidapi_gip/"
description: "SDL_HINT_JOYSTICK_HIDAPI_GIP – A variable controlling whether the new HIDAPI driver for wired Xbox One (GIP) controllers should be used."
---

<p>SDL_HINT_JOYSTICK_HIDAPI_GIP – A variable controlling whether the new HIDAPI driver for wired Xbox One (GIP) controllers should be used.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HIDAPI_GIP "SDL_JOYSTICK_HIDAPI_GIP"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: HIDAPI driver is not used.</p>
<p>• &quot;1&quot;: HIDAPI driver is used.</p>
<p>The default is the value of <b>SDL_HINT_JOYSTICK_HIDAPI_XBOX_ONE</b>.</p>
<p>This hint should be set before initializing joysticks and gamepads.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
