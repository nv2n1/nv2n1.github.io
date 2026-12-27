---
title: "SDL_GL_DestroyContext(3)"
name: "sdl_gl_destroycontext"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gl_destroycontext/"
description: "SDL_GL_DestroyContext – Delete an OpenGL context."
---

<p>SDL_GL_DestroyContext – Delete an OpenGL context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GL_DestroyContext(SDL_GLContext context);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>the OpenGL context to be deleted.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GL_CreateContext</b>(3)</p>
