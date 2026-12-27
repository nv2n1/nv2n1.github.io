---
title: "SDL_HINT_JOYSTICK_HIDAPI_PS3(3)"
name: "sdl_hint_joystick_hidapi_ps3"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_hidapi_ps3/"
description: "SDL_HINT_JOYSTICK_HIDAPI_PS3 – A variable controlling whether the HIDAPI driver for PS3 controllers should be used."
---

<p>SDL_HINT_JOYSTICK_HIDAPI_PS3 – A variable controlling whether the HIDAPI driver for PS3 controllers should be used.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HIDAPI_PS3 "SDL_JOYSTICK_HIDAPI_PS3"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: HIDAPI driver is not used.</p>
<p>• &quot;1&quot;: HIDAPI driver is used.</p>
<p>The default is the value of <b>SDL_HINT_JOYSTICK_HIDAPI</b> on macOS, and &quot;0&quot; on other platforms.</p>
<p>For official Sony driver (sixaxis.sys) use <b>SDL_HINT_JOYSTICK_HIDAPI_PS3_SIXAXIS_DRIVER</b>. See https://github.com/ViGEm/DsHidMini for an alternative driver on Windows.</p>
<p>This hint should be set before initializing joysticks and gamepads.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
