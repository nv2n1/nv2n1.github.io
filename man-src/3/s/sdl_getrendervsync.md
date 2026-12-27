---
title: "SDL_GetRenderVSync(3)"
name: "sdl_getrendervsync"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrendervsync/"
description: "SDL_GetRenderVSync – Get VSync of the given renderer."
---

<p>SDL_GetRenderVSync – Get VSync of the given renderer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetRenderVSync(SDL_Renderer *renderer, int *vsync);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer to toggle.</dd> 
<dt><i>vsync</i></dt> 
<dd>an int filled with the current vertical refresh sync interval. See <b>SDL_SetRenderVSync</b>() for the meaning of the value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetRenderVSync</b>(3)</p>
