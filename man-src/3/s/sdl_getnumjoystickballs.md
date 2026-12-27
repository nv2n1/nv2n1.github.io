---
title: "SDL_GetNumJoystickBalls(3)"
name: "sdl_getnumjoystickballs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getnumjoystickballs/"
description: "SDL_GetNumJoystickBalls – Get the number of trackballs on a joystick."
---

<p>SDL_GetNumJoystickBalls – Get the number of trackballs on a joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
int SDL_GetNumJoystickBalls(SDL_Joystick *joystick);</code></pre><h2>DESCRIPTION</h2>
<p>Joystick trackballs have only relative motion events associated with them and their state cannot be polled.</p>
<p>Most joysticks do not have trackballs.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>an <b>SDL_Joystick</b> structure containing joystick information.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of trackballs on success or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickBall</b>(3), <b>SDL_GetNumJoystickAxes</b>(3), <b>SDL_GetNumJoystickButtons</b>(3), <b>SDL_GetNumJoystickHats</b>(3)</p>
