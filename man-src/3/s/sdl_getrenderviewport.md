---
title: "SDL_GetRenderViewport(3)"
name: "sdl_getrenderviewport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrenderviewport/"
description: "SDL_GetRenderViewport – Get the drawing area for the current target."
---

<p>SDL_GetRenderViewport – Get the drawing area for the current target.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetRenderViewport(SDL_Renderer *renderer, SDL_Rect *rect);</code></pre><h2>DESCRIPTION</h2>
<p>Each render target has its own viewport. This function gets the viewport for the current render target.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>rect</i></dt> 
<dd>an <b>SDL_Rect</b> structure filled in with the current drawing area.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderViewportSet</b>(3), <b>SDL_SetRenderViewport</b>(3)</p>
