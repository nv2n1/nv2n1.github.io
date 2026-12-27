---
title: "SDL_GetSensorTypeForID(3)"
name: "sdl_getsensortypeforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsensortypeforid/"
description: "SDL_GetSensorTypeForID – Get the type of a sensor."
---

<p>SDL_GetSensorTypeForID – Get the type of a sensor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
SDL_SensorType SDL_GetSensorTypeForID(SDL_SensorID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any sensors are opened.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the sensor instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_SensorType</b>, or <b>SDL_SENSOR_INVALID</b> if <b>instance_id</b> is not valid.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
