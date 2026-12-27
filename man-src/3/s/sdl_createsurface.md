---
title: "SDL_CreateSurface(3)"
name: "sdl_createsurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createsurface/"
description: "SDL_CreateSurface – Allocate a new surface with a specific pixel format."
---

<p>SDL_CreateSurface – Allocate a new surface with a specific pixel format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_Surface * SDL_CreateSurface(int width, int height, SDL_PixelFormat format);</code></pre><h2>DESCRIPTION</h2>
<p>The pixels of the new surface are initialized to zero.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>width</i></dt> 
<dd>the width of the surface.</dd> 
<dt><i>height</i></dt> 
<dd>the height of the surface.</dd> 
<dt><i>format</i></dt> 
<dd>the <b>SDL_PixelFormat</b> for the new surface's pixel format.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the new <b>SDL_Surface</b> structure that is created or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateSurfaceFrom</b>(3), <b>SDL_DestroySurface</b>(3)</p>
