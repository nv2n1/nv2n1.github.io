---
title: "SDL_ScaleSurface(3)"
name: "sdl_scalesurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_scalesurface/"
description: "SDL_ScaleSurface – Creates a new surface identical to the existing surface, scaled to the desired size."
---

<p>SDL_ScaleSurface – Creates a new surface identical to the existing surface, scaled to the desired size.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_Surface * SDL_ScaleSurface(SDL_Surface *surface, int width, int height, SDL_ScaleMode scaleMode);</code></pre><h2>DESCRIPTION</h2>
<p>The returned surface should be freed with <b>SDL_DestroySurface</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the surface to duplicate and scale.</dd> 
<dt><i>width</i></dt> 
<dd>the width of the new surface.</dd> 
<dt><i>height</i></dt> 
<dd>the height of the new surface.</dd> 
<dt><i>scaleMode</i></dt> 
<dd>the <b>SDL_ScaleMode</b> to be used.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a copy of the surface or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DestroySurface</b>(3)</p>
