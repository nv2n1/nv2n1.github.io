---
title: "SDL_GetSensorType(3)"
name: "sdl_getsensortype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsensortype/"
description: "SDL_GetSensorType – Get the type of a sensor."
---

<p>SDL_GetSensorType – Get the type of a sensor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
SDL_SensorType SDL_GetSensorType(SDL_Sensor *sensor);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sensor</i></dt> 
<dd>the <b>SDL_Sensor</b> object to inspect.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_SensorType</b> type, or <b>SDL_SENSOR_INVALID</b> if <b>sensor</b> is NULL.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
