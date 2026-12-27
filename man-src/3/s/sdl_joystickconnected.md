---
title: "SDL_JoystickConnected(3)"
name: "sdl_joystickconnected"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_joystickconnected/"
description: "SDL_JoystickConnected – Get the status of a specified joystick."
---

<p>SDL_JoystickConnected – Get the status of a specified joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
bool SDL_JoystickConnected(SDL_Joystick *joystick);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the joystick to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the joystick has been opened, false if it has not; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
