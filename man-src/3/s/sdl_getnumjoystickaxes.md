---
title: "SDL_GetNumJoystickAxes(3)"
name: "sdl_getnumjoystickaxes"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getnumjoystickaxes/"
description: "SDL_GetNumJoystickAxes – Get the number of general axis controls on a joystick."
---

<p>SDL_GetNumJoystickAxes – Get the number of general axis controls on a joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
int SDL_GetNumJoystickAxes(SDL_Joystick *joystick);</code></pre><h2>DESCRIPTION</h2>
<p>Often, the directional pad on a game controller will either look like 4 separate buttons or a POV hat, and not axes, but all of this is up to the device and platform.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>an <b>SDL_Joystick</b> structure containing joystick information.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of axis controls/number of axes on success or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickAxis</b>(3), <b>SDL_GetNumJoystickBalls</b>(3), <b>SDL_GetNumJoystickButtons</b>(3), <b>SDL_GetNumJoystickHats</b>(3)</p>
