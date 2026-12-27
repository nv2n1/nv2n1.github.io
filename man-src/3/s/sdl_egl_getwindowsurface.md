---
title: "SDL_EGL_GetWindowSurface(3)"
name: "sdl_egl_getwindowsurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_egl_getwindowsurface/"
description: "SDL_EGL_GetWindowSurface – Get the EGL surface associated with the window."
---

<p>SDL_EGL_GetWindowSurface – Get the EGL surface associated with the window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_EGLSurface SDL_EGL_GetWindowSurface(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the EGLSurface pointer associated with the window, or NULL on failure.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
