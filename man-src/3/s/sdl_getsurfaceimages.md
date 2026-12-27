---
title: "SDL_GetSurfaceImages(3)"
name: "sdl_getsurfaceimages"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsurfaceimages/"
description: "SDL_GetSurfaceImages – Get an array including all versions of a surface."
---

<p>SDL_GetSurfaceImages – Get an array including all versions of a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_Surface ** SDL_GetSurfaceImages(SDL_Surface *surface, int *count);</code></pre><h2>DESCRIPTION</h2>
<p>This returns all versions of a surface, with the surface being queried as the first element in the returned array.</p>
<p>Freeing the array of surfaces does not affect the surfaces in the array. They are still referenced by the surface being queried and will be cleaned up normally.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to query.</dd> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of surface pointers returned, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a NULL terminated array of <b>SDL_Surface</b> pointers or NULL on failure; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddSurfaceAlternateImage</b>(3), <b>SDL_RemoveSurfaceAlternateImages</b>(3), <b>SDL_SurfaceHasAlternateImages</b>(3)</p>
