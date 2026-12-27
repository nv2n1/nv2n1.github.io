---
title: "SDL_GetJoystickConnectionState(3)"
name: "sdl_getjoystickconnectionstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickconnectionstate/"
description: "SDL_GetJoystickConnectionState – Get the connection state of a joystick."
---

<p>SDL_GetJoystickConnectionState – Get the connection state of a joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
SDL_JoystickConnectionState SDL_GetJoystickConnectionState(SDL_Joystick *joystick);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>joystick</i></dt> 
<dd>the joystick to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the connection state on success or <b>SDL_JOYSTICK_CONNECTION_INVALID</b> on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
