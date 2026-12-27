---
title: "SDL_LoadPNG(3)"
name: "sdl_loadpng"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_loadpng/"
description: "SDL_LoadPNG – Load a PNG image from a file."
---

<p>SDL_LoadPNG – Load a PNG image from a file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_Surface * SDL_LoadPNG(const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>This is intended as a convenience function for loading images from trusted sources. If you want to load arbitrary images you should use libpng or another image loading library designed with security in mind.</p>
<p>The new surface should be freed with <b>SDL_DestroySurface</b>(). Not doing so will result in a memory leak.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>the PNG file to load.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a new <b>SDL_Surface</b> structure or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DestroySurface</b>(3), <b>SDL_LoadPNG_IO</b>(3), <b>SDL_SavePNG</b>(3)</p>
