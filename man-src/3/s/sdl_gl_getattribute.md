---
title: "sdl_gl_getattribute(3)"
name: "sdl_gl_getattribute"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gl_getattribute/"
description: "SDL_GL_GetAttribute – Get the actual value for an attribute from the current context."
---

<p>SDL_GL_GetAttribute – Get the actual value for an attribute from the current context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GL_GetAttribute(SDL_GLAttr attr, int *value);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>attr</i></dt> 
<dd>an <b>SDL_GLAttr</b> enum value specifying the OpenGL attribute to get.</dd> 
<dt><i>value</i></dt> 
<dd>a pointer filled in with the current value of <b>attr</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GL_ResetAttributes</b>(3), <b><a href="/docs/linux/man/3-sdl_gl_setattribute/">SDL_GL_SetAttribute</a></b>(3)</p>
