---
title: "SDL_GetGamepadConnectionState(3)"
name: "sdl_getgamepadconnectionstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadconnectionstate/"
description: "SDL_GetGamepadConnectionState – Get the connection state of a gamepad."
---

<p>SDL_GetGamepadConnectionState – Get the connection state of a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_JoystickConnectionState SDL_GetGamepadConnectionState(SDL_Gamepad *gamepad);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>the gamepad object to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the connection state on success or <b>SDL_JOYSTICK_CONNECTION_INVALID</b> on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
