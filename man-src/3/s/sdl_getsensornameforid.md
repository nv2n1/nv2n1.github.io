---
title: "SDL_GetSensorNameForID(3)"
name: "sdl_getsensornameforid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsensornameforid/"
description: "SDL_GetSensorNameForID – Get the implementation dependent name of a sensor."
---

<p>SDL_GetSensorNameForID – Get the implementation dependent name of a sensor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
const char * SDL_GetSensorNameForID(SDL_SensorID instance_id);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called before any sensors are opened.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the sensor instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the sensor name, or NULL if <b>instance_id</b> is not valid.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
