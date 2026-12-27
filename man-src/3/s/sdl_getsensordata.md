---
title: "SDL_GetSensorData(3)"
name: "sdl_getsensordata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsensordata/"
description: "SDL_GetSensorData – Get the current state of an opened sensor."
---

<p>SDL_GetSensorData – Get the current state of an opened sensor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
bool SDL_GetSensorData(SDL_Sensor *sensor, float *data, int num_values);</code></pre><h2>DESCRIPTION</h2>
<p>The number of values and interpretation of the data is sensor dependent.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sensor</i></dt> 
<dd>the <b>SDL_Sensor</b> object to query.</dd> 
<dt><i>data</i></dt> 
<dd>a pointer filled with the current sensor state.</dd> 
<dt><i>num_values</i></dt> 
<dd>the number of values to write to data.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
