---
title: "SDL_HINT_JOYSTICK_HAPTIC_AXES(3)"
name: "sdl_hint_joystick_haptic_axes"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_haptic_axes/"
description: "SDL_HINT_JOYSTICK_HAPTIC_AXES – A variable containing a list of devices and their desired number of haptic (force feedback) enabled axis."
---

<p>SDL_HINT_JOYSTICK_HAPTIC_AXES – A variable containing a list of devices and their desired number of haptic (force feedback) enabled axis.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HAPTIC_AXES "SDL_JOYSTICK_HAPTIC_AXES"</code></pre><h2>DESCRIPTION</h2>
<p>The format of the string is a comma separated list of USB VID/PID pairs in hexadecimal form plus the number of desired axes, e.g.</p>
<p><b>0xAAAA/0xBBBB/1,0xCCCC/0xDDDD/3</b></p>
<p>This hint supports a &quot;wildcard&quot; device that will set the number of haptic axes on all initialized haptic devices which were not defined explicitly in this hint.</p>
<p><b>0xFFFF/0xFFFF/1</b></p>
<p>This hint should be set before a controller is opened. The number of haptic axes won't exceed the number of real axes found on the device.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.5.</p>
