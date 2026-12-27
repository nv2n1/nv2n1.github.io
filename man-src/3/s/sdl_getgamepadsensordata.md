---
title: "SDL_GetGamepadSensorData(3)"
name: "sdl_getgamepadsensordata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadsensordata/"
description: "SDL_GetGamepadSensorData – Get the current state of a gamepad sensor."
---

<p>SDL_GetGamepadSensorData – Get the current state of a gamepad sensor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_GetGamepadSensorData(SDL_Gamepad *gamepad, SDL_SensorType type, float *data, int num_values);</code></pre><h2>DESCRIPTION</h2>
<p>The number of values and interpretation of the data is sensor dependent. See the remarks in <b>SDL_SensorType</b> for details for each type of sensor.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad to query.</dd> 
<dt><i>type</i></dt> 
<dd>the type of sensor to query.</dd> 
<dt><i>data</i></dt> 
<dd>a pointer filled with the current sensor state.</dd> 
<dt><i>num_values</i></dt> 
<dd>the number of values to write to data.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
