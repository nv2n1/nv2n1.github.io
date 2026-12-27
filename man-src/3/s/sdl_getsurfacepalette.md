---
title: "SDL_GetSurfacePalette(3)"
name: "sdl_getsurfacepalette"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsurfacepalette/"
description: "SDL_GetSurfacePalette – Get the palette used by a surface."
---

<p>SDL_GetSurfacePalette – Get the palette used by a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_Palette * SDL_GetSurfacePalette(SDL_Surface *surface);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the palette used by the surface, or NULL if there is no palette used.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetSurfacePalette</b>(3)</p>
