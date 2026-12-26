---
title: "sdl_gl_loadlibrary(3)"
name: "sdl_gl_loadlibrary"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gl_loadlibrary/"
description: "SDL_GL_LoadLibrary – Dynamically load an OpenGL library."
---

<p>SDL_GL_LoadLibrary – Dynamically load an OpenGL library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GL_LoadLibrary(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>This should be done after initializing the video driver, but before creating any OpenGL windows. If no OpenGL library is loaded, the default library will be loaded upon creation of the first OpenGL window.</p>
<p>If you do this, you need to retrieve all of the GL functions used in your program from the dynamic library using <b>SDL_GL_GetProcAddress</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>path</i></dt> 
<dd>the platform dependent OpenGL library name, or NULL to open the default OpenGL library.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_gl_getprocaddress/">SDL_GL_GetProcAddress</a></b>(3), <b>SDL_GL_UnloadLibrary</b>(3)</p>
