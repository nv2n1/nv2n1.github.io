---
title: "SDL_SurfaceHasAlternateImages(3)"
name: "sdl_surfacehasalternateimages"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_surfacehasalternateimages/"
description: "SDL_SurfaceHasAlternateImages – Return whether a surface has alternate versions available."
---

<p>SDL_SurfaceHasAlternateImages – Return whether a surface has alternate versions available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_SurfaceHasAlternateImages(SDL_Surface *surface);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if alternate versions are available or false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddSurfaceAlternateImage</b>(3), <b>SDL_RemoveSurfaceAlternateImages</b>(3), <b>SDL_GetSurfaceImages</b>(3)</p>
