---
title: "SDL_GamepadSensorEnabled(3)"
name: "sdl_gamepadsensorenabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gamepadsensorenabled/"
description: "SDL_GamepadSensorEnabled – Query whether sensor data reporting is enabled for a gamepad."
---

<p>SDL_GamepadSensorEnabled – Query whether sensor data reporting is enabled for a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_GamepadSensorEnabled(SDL_Gamepad *gamepad, SDL_SensorType type);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad to query.</dd> 
<dt><i>type</i></dt> 
<dd>the type of sensor to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the sensor is enabled, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetGamepadSensorEnabled</b>(3)</p>
