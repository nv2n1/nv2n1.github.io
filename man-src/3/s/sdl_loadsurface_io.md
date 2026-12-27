---
title: "SDL_LoadSurface_IO(3)"
name: "sdl_loadsurface_io"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_loadsurface_io/"
description: "SDL_LoadSurface_IO – Load a BMP or PNG image from a seekable SDL data stream."
---

<p>SDL_LoadSurface_IO – Load a BMP or PNG image from a seekable SDL data stream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_Surface * SDL_LoadSurface_IO(SDL_IOStream *src, bool closeio);</code></pre><h2>DESCRIPTION</h2>
<p>The new surface should be freed with <b>SDL_DestroySurface</b>(). Not doing so will result in a memory leak.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>src</i></dt> 
<dd>the data stream for the surface.</dd> 
<dt><i>closeio</i></dt> 
<dd>if true, calls <b>SDL_CloseIO</b>() on <b>src</b> before returning, even in the case of an error.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a new <b>SDL_Surface</b> structure or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DestroySurface</b>(3), <b>SDL_LoadSurface</b>(3)</p>
