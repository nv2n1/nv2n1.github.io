---
title: "SDL_GetSensorID(3)"
name: "sdl_getsensorid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsensorid/"
description: "SDL_GetSensorID – Get the instance ID of a sensor."
---

<p>SDL_GetSensorID – Get the instance ID of a sensor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
SDL_SensorID SDL_GetSensorID(SDL_Sensor *sensor);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sensor</i></dt> 
<dd>the <b>SDL_Sensor</b> object to inspect.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the sensor instance ID, or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
