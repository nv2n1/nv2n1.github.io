---
title: "SDL_HINT_JOYSTICK_HIDAPI_PS3_SIXAXIS_DRIVER(3)"
name: "sdl_hint_joystick_hidapi_ps3_sixaxis_driver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_hidapi_ps3_sixaxis_driver/"
description: "SDL_HINT_JOYSTICK_HIDAPI_PS3_SIXAXIS_DRIVER – A variable controlling whether the Sony driver (sixaxis.sys) for PS3 controllers (Sixaxis/DualShock 3) should be used."
---

<p>SDL_HINT_JOYSTICK_HIDAPI_PS3_SIXAXIS_DRIVER – A variable controlling whether the Sony driver (sixaxis.sys) for PS3 controllers (Sixaxis/DualShock 3) should be used.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HIDAPI_PS3_SIXAXIS_DRIVER "SDL_JOYSTICK_HIDAPI_PS3_SIXAXIS_DRIVER"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Sony driver (sixaxis.sys) is not used.</p>
<p>• &quot;1&quot;: Sony driver (sixaxis.sys) is used.</p>
<p>The default value is 0.</p>
<p>This hint should be set before initializing joysticks and gamepads.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
