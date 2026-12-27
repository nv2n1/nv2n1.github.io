---
title: "SDL_GetSurfaceColorMod(3)"
name: "sdl_getsurfacecolormod"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsurfacecolormod/"
description: "SDL_GetSurfaceColorMod – Get the additional color value multiplied into blit operations."
---

<p>SDL_GetSurfaceColorMod – Get the additional color value multiplied into blit operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_GetSurfaceColorMod(SDL_Surface *surface, Uint8 *r, Uint8 *g, Uint8 *b);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to query.</dd> 
<dt><i>r</i></dt> 
<dd>a pointer filled in with the current red color value.</dd> 
<dt><i>g</i></dt> 
<dd>a pointer filled in with the current green color value.</dd> 
<dt><i>b</i></dt> 
<dd>a pointer filled in with the current blue color value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetSurfaceAlphaMod</b>(3), <b>SDL_SetSurfaceColorMod</b>(3)</p>
