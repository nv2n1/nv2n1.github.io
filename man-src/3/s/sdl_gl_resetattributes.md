---
title: "SDL_GL_ResetAttributes(3)"
name: "sdl_gl_resetattributes"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gl_resetattributes/"
description: "SDL_GL_ResetAttributes – Reset all previously set OpenGL context attributes to their default values."
---

<p>SDL_GL_ResetAttributes – Reset all previously set OpenGL context attributes to their default values.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
void SDL_GL_ResetAttributes(void);</code></pre><h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_gl_getattribute/">SDL_GL_GetAttribute</a></b>(3), <b><a href="/docs/linux/man/3-sdl_gl_setattribute/">SDL_GL_SetAttribute</a></b>(3)</p>
