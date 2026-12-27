---
title: "SDL_HINT_JOYSTICK_ZERO_CENTERED_DEVICES(3)"
name: "sdl_hint_joystick_zero_centered_devices"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_zero_centered_devices/"
description: "SDL_HINT_JOYSTICK_ZERO_CENTERED_DEVICES – A variable containing a list of devices known to have all axes centered at zero."
---

<p>SDL_HINT_JOYSTICK_ZERO_CENTERED_DEVICES – A variable containing a list of devices known to have all axes centered at zero.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_ZERO_CENTERED_DEVICES "SDL_JOYSTICK_ZERO_CENTERED_DEVICES"</code></pre><h2>DESCRIPTION</h2>
<p>The format of the string is a comma separated list of USB VID/PID pairs in hexadecimal form, e.g.</p>
<p><b>0xAAAA/0xBBBB,0xCCCC/0xDDDD</b></p>
<p>The variable can also take the form of &quot;@file&quot;, in which case the named file will be loaded and interpreted as the value of the variable.</p>
<p>This hint should be set before a controller is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
