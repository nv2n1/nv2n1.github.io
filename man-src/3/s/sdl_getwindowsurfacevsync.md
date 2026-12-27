---
title: "SDL_GetWindowSurfaceVSync(3)"
name: "sdl_getwindowsurfacevsync"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowsurfacevsync/"
description: "SDL_GetWindowSurfaceVSync – Get VSync for the window surface."
---

<p>SDL_GetWindowSurfaceVSync – Get VSync for the window surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GetWindowSurfaceVSync(SDL_Window *window, int *vsync);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd> 
<dt><i>vsync</i></dt> 
<dd>an int filled with the current vertical refresh sync interval. See <b>SDL_SetWindowSurfaceVSync</b>() for the meaning of the value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowSurfaceVSync</b>(3)</p>
