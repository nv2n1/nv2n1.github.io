---
title: "SDL_GetWindowSurface(3)"
name: "sdl_getwindowsurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowsurface/"
description: "SDL_GetWindowSurface – Get the SDL surface associated with the window."
---

<p>SDL_GetWindowSurface – Get the SDL surface associated with the window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_Surface * SDL_GetWindowSurface(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>A new surface will be created with the optimal format for the window, if necessary. This surface will be freed when the window is destroyed. Do not free this surface.</p>
<p>This surface will be invalidated if the window is resized. After resizing a window this function must be called again to return a valid surface.</p>
<p>You may not combine this with 3D or the rendering API on this window.</p>
<p>This function is affected by <b>SDL_HINT_FRAMEBUFFER_ACCELERATION</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the surface associated with the window, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DestroyWindowSurface</b>(3), <b>SDL_WindowHasSurface</b>(3), <b>SDL_UpdateWindowSurface</b>(3), <b>SDL_UpdateWindowSurfaceRects</b>(3)</p>
