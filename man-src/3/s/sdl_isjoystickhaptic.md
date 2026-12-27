---
title: "SDL_IsJoystickHaptic(3)"
name: "sdl_isjoystickhaptic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isjoystickhaptic/"
description: "SDL_IsJoystickHaptic – Query if a joystick has haptic features."
---

<p>SDL_IsJoystickHaptic – Query if a joystick has haptic features.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_IsJoystickHaptic(SDL_Joystick *joystick);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the <b>SDL_Joystick</b> to test for haptic capabilities.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the joystick is haptic or false if it isn't.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenHapticFromJoystick</b>(3)</p>
