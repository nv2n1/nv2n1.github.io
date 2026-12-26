---
title: "sdl_convertsurface(3)"
name: "sdl_convertsurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_convertsurface/"
description: "SDL_ConvertSurface – Copy an existing surface to a new surface of the specified format."
---

<p>SDL_ConvertSurface – Copy an existing surface to a new surface of the specified format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_Surface * SDL_ConvertSurface(SDL_Surface *surface, SDL_PixelFormat format);</code></pre><h2>DESCRIPTION</h2>
<p>This function is used to optimize images for faster <i>repeat</i> blitting. This is accomplished by converting the original and storing the result as a new surface. The new, optimized surface can then be used as the source for future blits, making them faster.</p>
<p>If you are converting to an indexed surface and want to map colors to a palette, you can use <b>SDL_ConvertSurfaceAndColorspace</b>() instead.</p>
<p>If the original surface has alternate images, the new surface will have a reference to them as well.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the existing <b>SDL_Surface</b> structure to convert.</dd> 
<dt><i>format</i></dt> 
<dd>the new pixel format.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the new <b>SDL_Surface</b> structure that is created or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ConvertSurfaceAndColorspace</b>(3), <b>SDL_DestroySurface</b>(3)</p>
