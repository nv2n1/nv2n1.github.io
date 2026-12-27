---
title: "SDL_UpdateWindowSurface(3)"
name: "sdl_updatewindowsurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_updatewindowsurface/"
description: "SDL_UpdateWindowSurface – Copy the window surface to the screen."
---

<p>SDL_UpdateWindowSurface – Copy the window surface to the screen.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_UpdateWindowSurface(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>This is the function you use to reflect any changes to the surface on the screen.</p>
<p>This function is equivalent to the SDL 1.2 API <b>SDL_Flip</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to update.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowSurface</b>(3), <b>SDL_UpdateWindowSurfaceRects</b>(3)</p>
