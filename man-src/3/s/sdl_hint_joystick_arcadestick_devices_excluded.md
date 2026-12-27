---
title: "SDL_HINT_JOYSTICK_ARCADESTICK_DEVICES_EXCLUDED(3)"
name: "sdl_hint_joystick_arcadestick_devices_excluded"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_arcadestick_devices_excluded/"
description: "SDL_HINT_JOYSTICK_ARCADESTICK_DEVICES_EXCLUDED – A variable containing a list of devices that are not arcade stick style controllers."
---

<p>SDL_HINT_JOYSTICK_ARCADESTICK_DEVICES_EXCLUDED – A variable containing a list of devices that are not arcade stick style controllers.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_ARCADESTICK_DEVICES_EXCLUDED "SDL_JOYSTICK_ARCADESTICK_DEVICES_EXCLUDED"</code></pre><h2>DESCRIPTION</h2>
<p>This will override <b>SDL_HINT_JOYSTICK_ARCADESTICK_DEVICES</b> and the built in device list.</p>
<p>The format of the string is a comma separated list of USB VID/PID pairs in hexadecimal form, e.g.</p>
<p><b>0xAAAA/0xBBBB,0xCCCC/0xDDDD</b></p>
<p>The variable can also take the form of &quot;@file&quot;, in which case the named file will be loaded and interpreted as the value of the variable.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
