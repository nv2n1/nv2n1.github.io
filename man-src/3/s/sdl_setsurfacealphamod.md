---
title: "SDL_SetSurfaceAlphaMod(3)"
name: "sdl_setsurfacealphamod"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setsurfacealphamod/"
description: "SDL_SetSurfaceAlphaMod – Set an additional alpha value used in blit operations."
---

<p>SDL_SetSurfaceAlphaMod – Set an additional alpha value used in blit operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_SetSurfaceAlphaMod(SDL_Surface *surface, Uint8 alpha);</code></pre><h2>DESCRIPTION</h2>
<p>When this surface is blitted, during the blit operation the source alpha value is modulated by this alpha value according to the following formula:</p>
<p><b>srcA = srcA * (alpha / 255)</b></p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to update.</dd> 
<dt><i>alpha</i></dt> 
<dd>the alpha value multiplied into blit operations.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetSurfaceAlphaMod</b>(3), <b>SDL_SetSurfaceColorMod</b>(3)</p>
