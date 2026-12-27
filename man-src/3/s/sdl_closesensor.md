---
title: "SDL_CloseSensor(3)"
name: "sdl_closesensor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_closesensor/"
description: "SDL_CloseSensor – Close a sensor previously opened with SDL_OpenSensor()."
---

<p>SDL_CloseSensor – Close a sensor previously opened with <b>SDL_OpenSensor</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
void SDL_CloseSensor(SDL_Sensor *sensor);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sensor</i></dt> 
<dd>the <b>SDL_Sensor</b> object to close.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
