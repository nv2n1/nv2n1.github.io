---
title: "SDL_GetSensorFromID(3)"
name: "sdl_getsensorfromid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsensorfromid/"
description: "SDL_GetSensorFromID – Return the SDL_Sensor associated with an instance ID."
---

<p>SDL_GetSensorFromID – Return the <b>SDL_Sensor</b> associated with an instance ID.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
SDL_Sensor * SDL_GetSensorFromID(SDL_SensorID instance_id);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the sensor instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>SDL_Sensor</b> object or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
