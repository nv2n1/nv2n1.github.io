---
title: "SDL_DestroyPalette(3)"
name: "sdl_destroypalette"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroypalette/"
description: "SDL_DestroyPalette – Free a palette created with SDL_CreatePalette()."
---

<p>SDL_DestroyPalette – Free a palette created with <b>SDL_CreatePalette</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
void SDL_DestroyPalette(SDL_Palette *palette);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>palette</i></dt> 
<dd>the <b>SDL_Palette</b> structure to be freed.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, as long as the palette is not modified or destroyed in another thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreatePalette</b>(3)</p>
