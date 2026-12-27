---
title: "SDL_GetGamepadSensorDataRate(3)"
name: "sdl_getgamepadsensordatarate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadsensordatarate/"
description: "SDL_GetGamepadSensorDataRate – Get the data rate (number of events per second) of a gamepad sensor."
---

<p>SDL_GetGamepadSensorDataRate – Get the data rate (number of events per second) of a gamepad sensor.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
float SDL_GetGamepadSensorDataRate(SDL_Gamepad *gamepad, SDL_SensorType type);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad to query.</dd> 
<dt><i>type</i></dt> 
<dd>the type of sensor to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the data rate, or 0.0f if the data rate is not available.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
