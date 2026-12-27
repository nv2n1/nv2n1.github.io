---
title: "SDL_GL_MakeCurrent(3)"
name: "sdl_gl_makecurrent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gl_makecurrent/"
description: "SDL_GL_MakeCurrent – Set up an OpenGL context for rendering into an OpenGL window."
---

<p>SDL_GL_MakeCurrent – Set up an OpenGL context for rendering into an OpenGL window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GL_MakeCurrent(SDL_Window *window, SDL_GLContext context);</code></pre><h2>DESCRIPTION</h2>
<p>The context must have been created with a compatible window.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to associate with the context.</dd> 
<dt><i>context</i></dt> 
<dd>the OpenGL context to associate with the window.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GL_CreateContext</b>(3)</p>
