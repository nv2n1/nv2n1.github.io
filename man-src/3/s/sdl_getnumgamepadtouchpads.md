---
title: "SDL_GetNumGamepadTouchpads(3)"
name: "sdl_getnumgamepadtouchpads"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getnumgamepadtouchpads/"
description: "SDL_GetNumGamepadTouchpads – Get the number of touchpads on a gamepad."
---

<p>SDL_GetNumGamepadTouchpads – Get the number of touchpads on a gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
int SDL_GetNumGamepadTouchpads(SDL_Gamepad *gamepad);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns number of touchpads.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetNumGamepadTouchpadFingers</b>(3)</p>
