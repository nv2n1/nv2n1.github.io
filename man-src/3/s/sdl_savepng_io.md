---
title: "SDL_SavePNG_IO(3)"
name: "sdl_savepng_io"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_savepng_io/"
description: "SDL_SavePNG_IO – Save a surface to a seekable SDL data stream in PNG format."
---

<p>SDL_SavePNG_IO – Save a surface to a seekable SDL data stream in PNG format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_SavePNG_IO(SDL_Surface *surface, SDL_IOStream *dst, bool closeio);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure containing the image to be saved.</dd> 
<dt><i>dst</i></dt> 
<dd>a data stream to save to.</dd> 
<dt><i>closeio</i></dt> 
<dd>if true, calls <b>SDL_CloseIO</b>() on <b>dst</b> before returning, even in the case of an error.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LoadPNG_IO</b>(3), <b>SDL_SavePNG</b>(3)</p>
