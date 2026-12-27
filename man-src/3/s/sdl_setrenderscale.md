---
title: "SDL_SetRenderScale(3)"
name: "sdl_setrenderscale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setrenderscale/"
description: "SDL_SetRenderScale – Set the drawing scale for rendering on the current target."
---

<p>SDL_SetRenderScale – Set the drawing scale for rendering on the current target.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetRenderScale(SDL_Renderer *renderer, float scaleX, float scaleY);</code></pre><h2>DESCRIPTION</h2>
<p>The drawing coordinates are scaled by the x/y scaling factors before they are used by the renderer. This allows resolution independent drawing with a single coordinate system.</p>
<p>If this results in scaling or subpixel drawing by the rendering backend, it will be handled using the appropriate quality hints. For best results use integer scaling factors.</p>
<p>Each render target has its own scale. This function sets the scale for the current render target.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>scaleX</i></dt> 
<dd>the horizontal scaling factor.</dd> 
<dt><i>scaleY</i></dt> 
<dd>the vertical scaling factor.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderScale</b>(3)</p>
