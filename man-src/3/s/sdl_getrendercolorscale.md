---
title: "SDL_GetRenderColorScale(3)"
name: "sdl_getrendercolorscale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrendercolorscale/"
description: "SDL_GetRenderColorScale – Get the color scale used for render operations."
---

<p>SDL_GetRenderColorScale – Get the color scale used for render operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetRenderColorScale(SDL_Renderer *renderer, float *scale);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>scale</i></dt> 
<dd>a pointer filled in with the current color scale value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetRenderColorScale</b>(3)</p>
