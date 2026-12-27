---
title: "SDL_GL_UnloadLibrary(3)"
name: "sdl_gl_unloadlibrary"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gl_unloadlibrary/"
description: "SDL_GL_UnloadLibrary – Unload the OpenGL library previously loaded by SDL_GL_LoadLibrary()."
---

<p>SDL_GL_UnloadLibrary – Unload the OpenGL library previously loaded by <b>SDL_GL_LoadLibrary</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
void SDL_GL_UnloadLibrary(void);</code></pre><h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_gl_loadlibrary/">SDL_GL_LoadLibrary</a></b>(3)</p>
