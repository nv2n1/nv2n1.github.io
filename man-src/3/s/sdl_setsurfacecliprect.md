---
title: "SDL_SetSurfaceClipRect(3)"
name: "sdl_setsurfacecliprect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setsurfacecliprect/"
description: "SDL_SetSurfaceClipRect – Set the clipping rectangle for a surface."
---

<p>SDL_SetSurfaceClipRect – Set the clipping rectangle for a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_SetSurfaceClipRect(SDL_Surface *surface, const SDL_Rect *rect);</code></pre><h2>DESCRIPTION</h2>
<p>When <b>surface</b> is the destination of a blit, only the area within the clip rectangle is drawn into.</p>
<p>Note that blits are automatically clipped to the edges of the source and destination surfaces.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to be clipped.</dd> 
<dt><i>rect</i></dt> 
<dd>the <b>SDL_Rect</b> structure representing the clipping rectangle, or NULL to disable clipping.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the rectangle intersects the surface, otherwise false and blits will be completely clipped.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetSurfaceClipRect</b>(3)</p>
