---
title: "SDL_GetNumJoystickButtons(3)"
name: "sdl_getnumjoystickbuttons"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getnumjoystickbuttons/"
description: "SDL_GetNumJoystickButtons – Get the number of buttons on a joystick."
---

<p>SDL_GetNumJoystickButtons – Get the number of buttons on a joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
int SDL_GetNumJoystickButtons(SDL_Joystick *joystick);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>an <b>SDL_Joystick</b> structure containing joystick information.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of buttons on success or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickButton</b>(3), <b>SDL_GetNumJoystickAxes</b>(3), <b>SDL_GetNumJoystickBalls</b>(3), <b>SDL_GetNumJoystickHats</b>(3)</p>
