---
title: "SDL_SetTexturePalette(3)"
name: "sdl_settexturepalette"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_settexturepalette/"
description: "SDL_SetTexturePalette – Set the palette used by a texture."
---

<p>SDL_SetTexturePalette – Set the palette used by a texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetTexturePalette(SDL_Texture *texture, SDL_Palette *palette);</code></pre><h2>DESCRIPTION</h2>
<p>Setting the palette keeps an internal reference to the palette, which can be safely destroyed afterwards.</p>
<p>A single palette can be shared with many textures.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to update.</dd> 
<dt><i>palette</i></dt> 
<dd>the <b>SDL_Palette</b> structure to use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreatePalette</b>(3), <b>SDL_GetTexturePalette</b>(3)</p>
