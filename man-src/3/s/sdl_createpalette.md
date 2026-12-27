---
title: "SDL_CreatePalette(3)"
name: "sdl_createpalette"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createpalette/"
description: "SDL_CreatePalette – Create a palette structure with the specified number of color entries."
---

<p>SDL_CreatePalette – Create a palette structure with the specified number of color entries.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
SDL_Palette * SDL_CreatePalette(int ncolors);</code></pre><h2>DESCRIPTION</h2>
<p>The palette entries are initialized to white.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>ncolors</i></dt> 
<dd>represents the number of color entries in the color palette.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new <b>SDL_Palette</b> structure on success or NULL on failure (e.g. if there wasn't enough memory); call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DestroyPalette</b>(3), <b>SDL_SetPaletteColors</b>(3), <b>SDL_SetSurfacePalette</b>(3)</p>
