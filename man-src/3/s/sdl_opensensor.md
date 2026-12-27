---
title: "SDL_OpenSensor(3)"
name: "sdl_opensensor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_opensensor/"
description: "SDL_OpenSensor – Open a sensor for use."
---

<p>SDL_OpenSensor – Open a sensor for use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
SDL_Sensor * SDL_OpenSensor(SDL_SensorID instance_id);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the sensor instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>SDL_Sensor</b> object or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
