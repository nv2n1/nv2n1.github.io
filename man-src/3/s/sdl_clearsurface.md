---
title: "SDL_ClearSurface(3)"
name: "sdl_clearsurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_clearsurface/"
description: "SDL_ClearSurface – Clear a surface with a specific color, with floating point precision."
---

<p>SDL_ClearSurface – Clear a surface with a specific color, with floating point precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_ClearSurface(SDL_Surface *surface, float r, float g, float b, float a);</code></pre><h2>DESCRIPTION</h2>
<p>This function handles all surface formats, and ignores any clip rectangle.</p>
<p>If the surface is YUV, the color is assumed to be in the sRGB colorspace, otherwise the color is assumed to be in the colorspace of the surface.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> to clear.</dd> 
<dt><i>r</i></dt> 
<dd>the red component of the pixel, normally in the range 0-1.</dd> 
<dt><i>g</i></dt> 
<dd>the green component of the pixel, normally in the range 0-1.</dd> 
<dt><i>b</i></dt> 
<dd>the blue component of the pixel, normally in the range 0-1.</dd> 
<dt><i>a</i></dt> 
<dd>the alpha component of the pixel, normally in the range 0-1.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
