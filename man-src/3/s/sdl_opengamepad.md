---
title: "SDL_OpenGamepad(3)"
name: "sdl_opengamepad"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_opengamepad/"
description: "SDL_OpenGamepad – Open a gamepad for use."
---

<p>SDL_OpenGamepad – Open a gamepad for use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
SDL_Gamepad * SDL_OpenGamepad(SDL_JoystickID instance_id);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance_id</i></dt> 
<dd>the joystick instance ID.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a gamepad identifier or NULL if an error occurred; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CloseGamepad</b>(3), <b>SDL_IsGamepad</b>(3)</p>
