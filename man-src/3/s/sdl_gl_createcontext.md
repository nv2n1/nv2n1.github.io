---
title: "SDL_GL_CreateContext(3)"
name: "sdl_gl_createcontext"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gl_createcontext/"
description: "SDL_GL_CreateContext – Create an OpenGL context for an OpenGL window, and make it current."
---

<p>SDL_GL_CreateContext – Create an OpenGL context for an OpenGL window, and make it current.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_GLContext SDL_GL_CreateContext(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>The OpenGL context will be created with the current states set through <b>SDL_GL_SetAttribute</b>().</p>
<p>The <b>SDL_Window</b> specified must have been created with the <b>SDL_WINDOW_OPENGL</b> flag, or context creation will fail.</p>
<p>Windows users new to OpenGL should note that, for historical reasons, GL functions added after OpenGL version 1.1 are not available by default. Those functions must be loaded at run-time, either with an OpenGL extension-handling library or with <b>SDL_GL_GetProcAddress</b>() and its related functions.</p>
<p><b>SDL_GLContext</b> is opaque to the application.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to associate with the context.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the OpenGL context associated with <b>window</b> or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GL_DestroyContext</b>(3), <b>SDL_GL_MakeCurrent</b>(3)</p>
