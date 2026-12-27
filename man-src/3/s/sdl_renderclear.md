---
title: "SDL_RenderClear(3)"
name: "sdl_renderclear"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderclear/"
description: "SDL_RenderClear – Clear the current rendering target with the drawing color."
---

<p>SDL_RenderClear – Clear the current rendering target with the drawing color.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderClear(SDL_Renderer *renderer);</code></pre><h2>DESCRIPTION</h2>
<p>This function clears the entire rendering target, ignoring the viewport and the clip rectangle. Note, that clearing will also set/fill all pixels of the rendering target to current renderer draw color, so make sure to invoke <b>SDL_SetRenderDrawColor</b>() when needed.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetRenderDrawColor</b>(3)</p>
