---
title: "SDL_GetSensorName(3)"
name: "sdl_getsensorname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsensorname/"
description: "SDL_GetSensorName – Get the implementation dependent name of a sensor."
---

<p>SDL_GetSensorName – Get the implementation dependent name of a sensor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
const char * SDL_GetSensorName(SDL_Sensor *sensor);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sensor</i></dt> 
<dd>the <b>SDL_Sensor</b> object.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the sensor name or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
