---
title: "SDL_GetSensors(3)"
name: "sdl_getsensors"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsensors/"
description: "SDL_GetSensors – Get a list of currently connected sensors."
---

<p>SDL_GetSensors – Get a list of currently connected sensors.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
SDL_SensorID * SDL_GetSensors(int *count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of sensors returned, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a 0 terminated array of sensor instance IDs or NULL on failure; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
