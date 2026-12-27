---
title: "SDL_STANDARD_GRAVITY(3)"
name: "sdl_standard_gravity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_standard_gravity/"
description: "SDL_STANDARD_GRAVITY – A constant to represent standard gravity for accelerometer sensors."
---

<p>SDL_STANDARD_GRAVITY – A constant to represent standard gravity for accelerometer sensors.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
#define SDL_STANDARD_GRAVITY    9.80665f</code></pre><h2>DESCRIPTION</h2>
<p>The accelerometer returns the current acceleration in SI meters per second squared. This measurement includes the force of gravity, so a device at rest will have an value of <b>SDL_STANDARD_GRAVITY</b> away from the center of the earth, which is a positive Y value.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
