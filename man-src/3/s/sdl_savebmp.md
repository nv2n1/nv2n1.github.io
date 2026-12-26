---
title: "sdl_savebmp(3)"
name: "sdl_savebmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_savebmp/"
description: "SDL_SaveBMP – Save a surface to a file in BMP format."
---

<p>SDL_SaveBMP – Save a surface to a file in BMP format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_SaveBMP(SDL_Surface *surface, const char *file);</code></pre><h2>DESCRIPTION</h2>
<p>Surfaces with a 24-bit, 32-bit and paletted 8-bit format get saved in the BMP directly. Other RGB formats with 8-bit or higher get converted to a 24-bit surface or, if they have an alpha mask or a colorkey, to a 32-bit surface before they are saved. YUV and paletted 1-bit and 4-bit formats are not supported.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure containing the image to be saved.</dd> 
<dt><i>file</i></dt> 
<dd>a file to save to.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_loadbmp/">SDL_LoadBMP</a></b>(3), <b>SDL_SaveBMP_IO</b>(3)</p>
