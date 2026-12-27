---
title: "SDL_GL_GetCurrentWindow(3)"
name: "sdl_gl_getcurrentwindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gl_getcurrentwindow/"
description: "SDL_GL_GetCurrentWindow – Get the currently active OpenGL window."
---

<p>SDL_GL_GetCurrentWindow – Get the currently active OpenGL window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_Window * SDL_GL_GetCurrentWindow(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the currently active OpenGL window on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
