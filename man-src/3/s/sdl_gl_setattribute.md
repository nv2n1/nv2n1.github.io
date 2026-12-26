---
title: "sdl_gl_setattribute(3)"
name: "sdl_gl_setattribute"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gl_setattribute/"
description: "SDL_GL_SetAttribute – Set an OpenGL window attribute before window creation."
---

<p>SDL_GL_SetAttribute – Set an OpenGL window attribute before window creation.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GL_SetAttribute(SDL_GLAttr attr, int value);</code></pre><h2>DESCRIPTION</h2>
<p>This function sets the OpenGL attribute <b>attr</b> to <b>value</b>. The requested attributes should be set before creating an OpenGL window. You should use <b>SDL_GL_GetAttribute</b>() to check the values after creating the OpenGL context, since the values obtained can differ from the requested ones.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>attr</i></dt> 
<dd>an enum value specifying the OpenGL attribute to set.</dd> 
<dt><i>value</i></dt> 
<dd>the desired value for the attribute.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GL_CreateContext</b>(3), <b><a href="/docs/linux/man/3-sdl_gl_getattribute/">SDL_GL_GetAttribute</a></b>(3), <b>SDL_GL_ResetAttributes</b>(3)</p>
