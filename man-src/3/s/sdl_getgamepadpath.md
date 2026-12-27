---
title: "SDL_GetGamepadPath(3)"
name: "sdl_getgamepadpath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadpath/"
description: "SDL_GetGamepadPath – Get the implementation-dependent path for an opened gamepad."
---

<p>SDL_GetGamepadPath – Get the implementation-dependent path for an opened gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
const char * SDL_GetGamepadPath(SDL_Gamepad *gamepad);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad identifier previously returned by <b>SDL_OpenGamepad</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the implementation dependent path for the gamepad, or NULL if there is no path or the identifier passed is invalid.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadPathForID</b>(3)</p>
