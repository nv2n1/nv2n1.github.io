---
title: "SDL_GetSensorProperties(3)"
name: "sdl_getsensorproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsensorproperties/"
description: "SDL_GetSensorProperties – Get the properties associated with a sensor."
---

<p>SDL_GetSensorProperties – Get the properties associated with a sensor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
SDL_PropertiesID SDL_GetSensorProperties(SDL_Sensor *sensor);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sensor</i></dt> 
<dd>the <b>SDL_Sensor</b> object.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
