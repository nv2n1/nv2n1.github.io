---
title: "SDL_HINT_JOYSTICK_LINUX_DEADZONES(3)"
name: "sdl_hint_joystick_linux_deadzones"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_linux_deadzones/"
description: "SDL_HINT_JOYSTICK_LINUX_DEADZONES – A variable controlling whether joysticks on Linux adhere to their HID-defined deadzones or return unfiltered values."
---

<p>SDL_HINT_JOYSTICK_LINUX_DEADZONES – A variable controlling whether joysticks on Linux adhere to their HID-defined deadzones or return unfiltered values.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_LINUX_DEADZONES "SDL_JOYSTICK_LINUX_DEADZONES"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Return unfiltered joystick axis values. (default)</p>
<p>• &quot;1&quot;: Return axis values with deadzones taken into account.</p>
<p>This hint should be set before a controller is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
