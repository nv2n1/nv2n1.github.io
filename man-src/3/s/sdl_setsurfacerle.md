---
title: "SDL_SetSurfaceRLE(3)"
name: "sdl_setsurfacerle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setsurfacerle/"
description: "SDL_SetSurfaceRLE – Set the RLE acceleration hint for a surface."
---

<p>SDL_SetSurfaceRLE – Set the RLE acceleration hint for a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_SetSurfaceRLE(SDL_Surface *surface, bool enabled);</code></pre><h2>DESCRIPTION</h2>
<p>If RLE is enabled, color key and alpha blending blits are much faster, but the surface must be locked before directly accessing the pixels.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to optimize.</dd> 
<dt><i>enabled</i></dt> 
<dd>true to enable RLE acceleration, false to disable it.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_blitsurface/">SDL_BlitSurface</a></b>(3), <b><a href="/docs/linux/man/3-sdl_locksurface/">SDL_LockSurface</a></b>(3), <b><a href="/docs/linux/man/3-sdl_unlocksurface/">SDL_UnlockSurface</a></b>(3)</p>
