---
title: "SDL_CreateSurfaceFrom(3)"
name: "sdl_createsurfacefrom"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createsurfacefrom/"
description: "SDL_CreateSurfaceFrom – Allocate a new surface with a specific pixel format and existing pixel data."
---

<p>SDL_CreateSurfaceFrom – Allocate a new surface with a specific pixel format and existing pixel data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_Surface * SDL_CreateSurfaceFrom(int width, int height, SDL_PixelFormat format, void *pixels, int pitch);</code></pre><h2>DESCRIPTION</h2>
<p>No copy is made of the pixel data. Pixel data is not managed automatically; you must free the surface before you free the pixel data.</p>
<p>Pitch is the offset in bytes from one row of pixels to the next, e.g. <b>width*4</b> for <b>SDL_PIXELFORMAT_RGBA8888</b>.</p>
<p>You may pass NULL for pixels and 0 for pitch to create a surface that you will fill in with valid values later.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>width</i></dt> 
<dd>the width of the surface.</dd> 
<dt><i>height</i></dt> 
<dd>the height of the surface.</dd> 
<dt><i>format</i></dt> 
<dd>the <b>SDL_PixelFormat</b> for the new surface's pixel format.</dd> 
<dt><i>pixels</i></dt> 
<dd>a pointer to existing pixel data.</dd> 
<dt><i>pitch</i></dt> 
<dd>the number of bytes between each row, including padding.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the new <b>SDL_Surface</b> structure that is created or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateSurface</b>(3), <b>SDL_DestroySurface</b>(3)</p>
