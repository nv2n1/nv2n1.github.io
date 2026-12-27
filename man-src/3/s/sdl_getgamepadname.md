---
title: "SDL_GetGamepadName(3)"
name: "sdl_getgamepadname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgamepadname/"
description: "SDL_GetGamepadName – Get the implementation-dependent name for an opened gamepad."
---

<p>SDL_GetGamepadName – Get the implementation-dependent name for an opened gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
const char * SDL_GetGamepadName(SDL_Gamepad *gamepad);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad identifier previously returned by <b>SDL_OpenGamepad</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the implementation dependent name for the gamepad, or NULL if there is no name or the identifier passed is invalid.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadNameForID</b>(3)</p>
