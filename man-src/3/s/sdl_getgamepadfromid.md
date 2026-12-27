---
title: "SDL_GetGamepadFromID(3)"
name: "sdl_getgamepadfromid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadfromid/"
description: "SDL_GetGamepadFromID – Get the SDL_Gamepad associated with a joystick instance ID, if it has been opened."
---

<p>SDL_GetGamepadFromID – Get the <b>SDL_Gamepad</b> associated with a joystick instance ID, if it has been opened.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_Gamepad * SDL_GetGamepadFromID(SDL_JoystickID instance_id);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID of the gamepad.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>SDL_Gamepad</b> on success or NULL on failure or if it hasn't been opened yet; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
