---
title: "SDL_GetSurfaceAlphaMod(3)"
name: "sdl_getsurfacealphamod"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsurfacealphamod/"
description: "SDL_GetSurfaceAlphaMod – Get the additional alpha value used in blit operations."
---

<p>SDL_GetSurfaceAlphaMod – Get the additional alpha value used in blit operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_GetSurfaceAlphaMod(SDL_Surface *surface, Uint8 *alpha);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to query.</dd> 
<dt><i>alpha</i></dt> 
<dd>a pointer filled in with the current alpha value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetSurfaceColorMod</b>(3), <b>SDL_SetSurfaceAlphaMod</b>(3)</p>
