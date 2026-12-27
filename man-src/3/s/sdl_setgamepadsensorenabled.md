---
title: "SDL_SetGamepadSensorEnabled(3)"
name: "sdl_setgamepadsensorenabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setgamepadsensorenabled/"
description: "SDL_SetGamepadSensorEnabled – Set whether data reporting for a gamepad sensor is enabled."
---

<p>SDL_SetGamepadSensorEnabled – Set whether data reporting for a gamepad sensor is enabled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
bool SDL_SetGamepadSensorEnabled(SDL_Gamepad *gamepad, SDL_SensorType type, bool enabled);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad to update.</dd> 
<dt><i>type</i></dt> 
<dd>the type of sensor to enable/disable.</dd> 
<dt><i>enabled</i></dt> 
<dd>whether data reporting should be enabled.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GamepadHasSensor</b>(3), <b>SDL_GamepadSensorEnabled</b>(3)</p>
