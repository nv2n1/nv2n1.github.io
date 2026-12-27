---
title: "SDL_GetJoystickID(3)"
name: "sdl_getjoystickid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickid/"
description: "SDL_GetJoystickID – Get the instance ID of an opened joystick."
---

<p>SDL_GetJoystickID – Get the instance ID of an opened joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
SDL_JoystickID SDL_GetJoystickID(SDL_Joystick *joystick);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>an <b>SDL_Joystick</b> structure containing joystick information.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the instance ID of the specified joystick on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
