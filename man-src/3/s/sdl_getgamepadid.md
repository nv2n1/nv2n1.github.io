---
title: "SDL_GetGamepadID(3)"
name: "sdl_getgamepadid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadid/"
description: "SDL_GetGamepadID – Get the instance ID of an opened gamepad."
---

<p>SDL_GetGamepadID – Get the instance ID of an opened gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_JoystickID SDL_GetGamepadID(SDL_Gamepad *gamepad);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad identifier previously returned by <b>SDL_OpenGamepad</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the instance ID of the specified gamepad on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
