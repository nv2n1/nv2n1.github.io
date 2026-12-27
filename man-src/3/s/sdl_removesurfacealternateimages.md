---
title: "SDL_RemoveSurfaceAlternateImages(3)"
name: "sdl_removesurfacealternateimages"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_removesurfacealternateimages/"
description: "SDL_RemoveSurfaceAlternateImages – Remove all alternate versions of a surface."
---

<p>SDL_RemoveSurfaceAlternateImages – Remove all alternate versions of a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
void SDL_RemoveSurfaceAlternateImages(SDL_Surface *surface);</code></pre><h2>DESCRIPTION</h2>
<p>This function removes a reference from all the alternative versions, destroying them if this is the last reference to them.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to update.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddSurfaceAlternateImage</b>(3), <b>SDL_GetSurfaceImages</b>(3), <b>SDL_SurfaceHasAlternateImages</b>(3)</p>
