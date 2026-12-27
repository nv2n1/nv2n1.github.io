---
title: "SDL_SetSurfaceColorMod(3)"
name: "sdl_setsurfacecolormod"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setsurfacecolormod/"
description: "SDL_SetSurfaceColorMod – Set an additional color value multiplied into blit operations."
---

<p>SDL_SetSurfaceColorMod – Set an additional color value multiplied into blit operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_SetSurfaceColorMod(SDL_Surface *surface, Uint8 r, Uint8 g, Uint8 b);</code></pre><h2>DESCRIPTION</h2>
<p>When this surface is blitted, during the blit operation each source color channel is modulated by the appropriate color value according to the following formula:</p>
<p><b>srcC = srcC * (color / 255)</b></p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to update.</dd> 
<dt><i>r</i></dt> 
<dd>the red color value multiplied into blit operations.</dd> 
<dt><i>g</i></dt> 
<dd>the green color value multiplied into blit operations.</dd> 
<dt><i>b</i></dt> 
<dd>the blue color value multiplied into blit operations.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetSurfaceColorMod</b>(3), <b>SDL_SetSurfaceAlphaMod</b>(3)</p>
