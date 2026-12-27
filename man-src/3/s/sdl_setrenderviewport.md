---
title: "SDL_SetRenderViewport(3)"
name: "sdl_setrenderviewport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setrenderviewport/"
description: "SDL_SetRenderViewport – Set the drawing area for rendering on the current target."
---

<p>SDL_SetRenderViewport – Set the drawing area for rendering on the current target.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetRenderViewport(SDL_Renderer *renderer, const SDL_Rect *rect);</code></pre><h2>DESCRIPTION</h2>
<p>Drawing will clip to this area (separately from any clipping done with <b>SDL_SetRenderClipRect</b>), and the top left of the area will become coordinate (0, 0) for future drawing commands.</p>
<p>The area's width and height must be &gt;= 0.</p>
<p>Each render target has its own viewport. This function sets the viewport for the current render target.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>rect</i></dt> 
<dd>the <b>SDL_Rect</b> structure representing the drawing area, or NULL to set the viewport to the entire target.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderViewport</b>(3), <b>SDL_RenderViewportSet</b>(3)</p>
