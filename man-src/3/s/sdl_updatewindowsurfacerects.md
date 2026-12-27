---
title: "SDL_UpdateWindowSurfaceRects(3)"
name: "sdl_updatewindowsurfacerects"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_updatewindowsurfacerects/"
description: "SDL_UpdateWindowSurfaceRects – Copy areas of the window surface to the screen."
---

<p>SDL_UpdateWindowSurfaceRects – Copy areas of the window surface to the screen.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_UpdateWindowSurfaceRects(SDL_Window *window, const SDL_Rect *rects, int numrects);</code></pre><h2>DESCRIPTION</h2>
<p>This is the function you use to reflect changes to portions of the surface on the screen.</p>
<p>This function is equivalent to the SDL 1.2 API <b>SDL_UpdateRects</b>().</p>
<p>Note that this function will update _at least_ the rectangles specified, but this is only intended as an optimization; in practice, this might update more of the screen (or all of the screen!), depending on what method SDL uses to send pixels to the system.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to update.</dd> 
<dt><i>rects</i></dt> 
<dd>an array of <b>SDL_Rect</b> structures representing areas of the surface to copy, in pixels.</dd> 
<dt><i>numrects</i></dt> 
<dd>the number of rectangles.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowSurface</b>(3), <b>SDL_UpdateWindowSurface</b>(3)</p>
