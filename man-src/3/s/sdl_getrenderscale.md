---
title: "SDL_GetRenderScale(3)"
name: "sdl_getrenderscale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrenderscale/"
description: "SDL_GetRenderScale – Get the drawing scale for the current target."
---

<p>SDL_GetRenderScale – Get the drawing scale for the current target.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetRenderScale(SDL_Renderer *renderer, float *scaleX, float *scaleY);</code></pre><h2>DESCRIPTION</h2>
<p>Each render target has its own scale. This function gets the scale for the current render target.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>scaleX</i></dt> 
<dd>a pointer filled in with the horizontal scaling factor.</dd> 
<dt><i>scaleY</i></dt> 
<dd>a pointer filled in with the vertical scaling factor.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetRenderScale</b>(3)</p>
