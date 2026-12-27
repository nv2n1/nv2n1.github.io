---
title: "SDL_SetSurfacePalette(3)"
name: "sdl_setsurfacepalette"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setsurfacepalette/"
description: "SDL_SetSurfacePalette – Set the palette used by a surface."
---

<p>SDL_SetSurfacePalette – Set the palette used by a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_SetSurfacePalette(SDL_Surface *surface, SDL_Palette *palette);</code></pre><h2>DESCRIPTION</h2>
<p>Setting the palette keeps an internal reference to the palette, which can be safely destroyed afterwards.</p>
<p>A single palette can be shared with many surfaces.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to update.</dd> 
<dt><i>palette</i></dt> 
<dd>the <b>SDL_Palette</b> structure to use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreatePalette</b>(3), <b>SDL_GetSurfacePalette</b>(3)</p>
