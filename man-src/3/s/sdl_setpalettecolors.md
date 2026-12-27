---
title: "SDL_SetPaletteColors(3)"
name: "sdl_setpalettecolors"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setpalettecolors/"
description: "SDL_SetPaletteColors – Set a range of colors in a palette."
---

<p>SDL_SetPaletteColors – Set a range of colors in a palette.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
bool SDL_SetPaletteColors(SDL_Palette *palette, const SDL_Color *colors, int firstcolor, int ncolors);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>palette</i></dt> 
<dd>the <b>SDL_Palette</b> structure to modify.</dd> 
<dt><i>colors</i></dt> 
<dd>an array of <b>SDL_Color</b> structures to copy into the palette.</dd> 
<dt><i>firstcolor</i></dt> 
<dd>the index of the first palette entry to modify.</dd> 
<dt><i>ncolors</i></dt> 
<dd>the number of entries to modify.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, as long as the palette is not modified or destroyed in another thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
