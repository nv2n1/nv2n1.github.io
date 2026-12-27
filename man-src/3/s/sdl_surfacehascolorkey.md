---
title: "SDL_SurfaceHasColorKey(3)"
name: "sdl_surfacehascolorkey"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_surfacehascolorkey/"
description: "SDL_SurfaceHasColorKey – Returns whether the surface has a color key."
---

<p>SDL_SurfaceHasColorKey – Returns whether the surface has a color key.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_SurfaceHasColorKey(SDL_Surface *surface);</code></pre><h2>DESCRIPTION</h2>
<p>It is safe to pass a NULL <b>surface</b> here; it will return false.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the surface has a color key, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetSurfaceColorKey</b>(3), <b>SDL_GetSurfaceColorKey</b>(3)</p>
