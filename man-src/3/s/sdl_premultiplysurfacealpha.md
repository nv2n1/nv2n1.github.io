---
title: "SDL_PremultiplySurfaceAlpha(3)"
name: "sdl_premultiplysurfacealpha"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_premultiplysurfacealpha/"
description: "SDL_PremultiplySurfaceAlpha – Premultiply the alpha in a surface."
---

<p>SDL_PremultiplySurfaceAlpha – Premultiply the alpha in a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_PremultiplySurfaceAlpha(SDL_Surface *surface, bool linear);</code></pre><h2>DESCRIPTION</h2>
<p>This is safe to use with src == dst, but not for other overlapping areas.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the surface to modify.</dd> 
<dt><i>linear</i></dt> 
<dd>true to convert from sRGB to linear space for the alpha multiplication, false to do multiplication in sRGB space.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
