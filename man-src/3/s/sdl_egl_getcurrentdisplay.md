---
title: "SDL_EGL_GetCurrentDisplay(3)"
name: "sdl_egl_getcurrentdisplay"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_egl_getcurrentdisplay/"
description: "SDL_EGL_GetCurrentDisplay – Get the currently active EGL display."
---

<p>SDL_EGL_GetCurrentDisplay – Get the currently active EGL display.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_EGLDisplay SDL_EGL_GetCurrentDisplay(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the currently active EGL display or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
