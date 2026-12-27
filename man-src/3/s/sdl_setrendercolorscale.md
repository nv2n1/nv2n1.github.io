---
title: "SDL_SetRenderColorScale(3)"
name: "sdl_setrendercolorscale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setrendercolorscale/"
description: "SDL_SetRenderColorScale – Set the color scale used for render operations."
---

<p>SDL_SetRenderColorScale – Set the color scale used for render operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetRenderColorScale(SDL_Renderer *renderer, float scale);</code></pre><h2>DESCRIPTION</h2>
<p>The color scale is an additional scale multiplied into the pixel color value while rendering. This can be used to adjust the brightness of colors during HDR rendering, or changing HDR video brightness when playing on an SDR display.</p>
<p>The color scale does not affect the alpha channel, only the color brightness.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>scale</i></dt> 
<dd>the color scale value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderColorScale</b>(3)</p>
