---
title: "SDL_DuplicateSurface(3)"
name: "sdl_duplicatesurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_duplicatesurface/"
description: "SDL_DuplicateSurface – Creates a new surface identical to the existing surface."
---

<p>SDL_DuplicateSurface – Creates a new surface identical to the existing surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_Surface * SDL_DuplicateSurface(SDL_Surface *surface);</code></pre><h2>DESCRIPTION</h2>
<p>If the original surface has alternate images, the new surface will have a reference to them as well.</p>
<p>The returned surface should be freed with <b>SDL_DestroySurface</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the surface to duplicate.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a copy of the surface or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DestroySurface</b>(3)</p>
