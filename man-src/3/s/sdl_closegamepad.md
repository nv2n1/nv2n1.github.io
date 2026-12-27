---
title: "SDL_CloseGamepad(3)"
name: "sdl_closegamepad"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_closegamepad/"
description: "SDL_CloseGamepad – Close a gamepad previously opened with SDL_OpenGamepad()."
---

<p>SDL_CloseGamepad – Close a gamepad previously opened with <b>SDL_OpenGamepad</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
void SDL_CloseGamepad(SDL_Gamepad *gamepad);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>gamepad</i></dt> 
<dd>a gamepad identifier previously returned by <b>SDL_OpenGamepad</b>().  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenGamepad</b>(3)</p>
