---
title: "SDL_GetSurfaceClipRect(3)"
name: "sdl_getsurfacecliprect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsurfacecliprect/"
description: "SDL_GetSurfaceClipRect – Get the clipping rectangle for a surface."
---

<p>SDL_GetSurfaceClipRect – Get the clipping rectangle for a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_GetSurfaceClipRect(SDL_Surface *surface, SDL_Rect *rect);</code></pre><h2>DESCRIPTION</h2>
<p>When <b>surface</b> is the destination of a blit, only the area within the clip rectangle is drawn into.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure representing the surface to be clipped.</dd> 
<dt><i>rect</i></dt> 
<dd>an <b>SDL_Rect</b> structure filled in with the clipping rectangle for the surface.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetSurfaceClipRect</b>(3)</p>
