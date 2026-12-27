---
title: "SDL_UpdateSensors(3)"
name: "sdl_updatesensors"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_updatesensors/"
description: "SDL_UpdateSensors – Update the current state of the open sensors."
---

<p>SDL_UpdateSensors – Update the current state of the open sensors.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
void SDL_UpdateSensors(void);</code></pre><h2>DESCRIPTION</h2>
<p>This is called automatically by the event loop if sensor events are enabled.</p>
<p>This needs to be called from the thread that initialized the sensor subsystem.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
