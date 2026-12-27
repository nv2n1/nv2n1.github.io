---
title: "SDL_AddSurfaceAlternateImage(3)"
name: "sdl_addsurfacealternateimage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_addsurfacealternateimage/"
description: "SDL_AddSurfaceAlternateImage – Add an alternate version of a surface."
---

<p>SDL_AddSurfaceAlternateImage – Add an alternate version of a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_AddSurfaceAlternateImage(SDL_Surface *surface, SDL_Surface *image);</code></pre><h2>DESCRIPTION</h2>
<p>This function adds an alternate version of this surface, usually used for content with high DPI representations like cursors or icons. The size, format, and content do not need to match the original surface, and these alternate versions will not be updated when the original surface changes.</p>
<p>This function adds a reference to the alternate version, so you should call <b>SDL_DestroySurface</b>() on the image after this call.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to update.</dd> 
<dt><i>image</i></dt> 
<dd>a pointer to an alternate <b>SDL_Surface</b> to associate with this surface.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RemoveSurfaceAlternateImages</b>(3), <b>SDL_GetSurfaceImages</b>(3), <b>SDL_SurfaceHasAlternateImages</b>(3)</p>
