---
title: "SDL_ReadSurfacePixelFloat(3)"
name: "sdl_readsurfacepixelfloat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_readsurfacepixelfloat/"
description: "SDL_ReadSurfacePixelFloat – Retrieves a single pixel from a surface."
---

<p>SDL_ReadSurfacePixelFloat – Retrieves a single pixel from a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_ReadSurfacePixelFloat(SDL_Surface *surface, int x, int y, float *r, float *g, float *b, float *a);</code></pre><h2>DESCRIPTION</h2>
<p>This function prioritizes correctness over speed: it is suitable for unit tests, but is not intended for use in a game engine.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the surface to read.</dd> 
<dt><i>x</i></dt> 
<dd>the horizontal coordinate, 0 &lt;= x &lt; width.</dd> 
<dt><i>y</i></dt> 
<dd>the vertical coordinate, 0 &lt;= y &lt; height.</dd> 
<dt><i>r</i></dt> 
<dd>a pointer filled in with the red channel, normally in the range 0-1, or NULL to ignore this channel.</dd> 
<dt><i>g</i></dt> 
<dd>a pointer filled in with the green channel, normally in the range 0-1, or NULL to ignore this channel.</dd> 
<dt><i>b</i></dt> 
<dd>a pointer filled in with the blue channel, normally in the range 0-1, or NULL to ignore this channel.</dd> 
<dt><i>a</i></dt> 
<dd>a pointer filled in with the alpha channel, normally in the range 0-1, or NULL to ignore this channel.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
