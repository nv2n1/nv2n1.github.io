---
title: "SDL_GetTexturePalette(3)"
name: "sdl_gettexturepalette"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gettexturepalette/"
description: "SDL_GetTexturePalette – Get the palette used by a texture."
---

<p>SDL_GetTexturePalette – Get the palette used by a texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_Palette * SDL_GetTexturePalette(SDL_Texture *texture);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>texture</i></dt> 
<dd>the texture to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the palette used by the texture, or NULL if there is no palette used.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetTexturePalette</b>(3)</p>
