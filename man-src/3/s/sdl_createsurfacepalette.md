---
title: "SDL_CreateSurfacePalette(3)"
name: "sdl_createsurfacepalette"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createsurfacepalette/"
description: "SDL_CreateSurfacePalette – Create a palette and associate it with a surface."
---

<p>SDL_CreateSurfacePalette – Create a palette and associate it with a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_Palette * SDL_CreateSurfacePalette(SDL_Surface *surface);</code></pre><h2>DESCRIPTION</h2>
<p>This function creates a palette compatible with the provided surface. The palette is then returned for you to modify, and the surface will automatically use the new palette in future operations. You do not need to destroy the returned palette, it will be freed when the reference count reaches 0, usually when the surface is destroyed.</p>
<p>Bitmap surfaces (with format <b>SDL_PIXELFORMAT_INDEX1LSB</b> or <b>SDL_PIXELFORMAT_INDEX1MSB</b>) will have the palette initialized with 0 as white and 1 as black. Other surfaces will get a palette initialized with white in every entry.</p>
<p>If this function is called for a surface that already has a palette, a new palette will be created to replace it.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to update.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>SDL_Palette</b> structure on success or NULL on failure (e.g. if the surface didn't have an index format); call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetPaletteColors</b>(3)</p>
