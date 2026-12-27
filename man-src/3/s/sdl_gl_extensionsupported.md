---
title: "SDL_GL_ExtensionSupported(3)"
name: "sdl_gl_extensionsupported"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gl_extensionsupported/"
description: "SDL_GL_ExtensionSupported – Check if an OpenGL extension is supported for the current context."
---

<p>SDL_GL_ExtensionSupported – Check if an OpenGL extension is supported for the current context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GL_ExtensionSupported(const char *extension);</code></pre><h2>DESCRIPTION</h2>
<p>This function operates on the current GL context; you must have created a context and it must be current before calling this function. Do not assume that all contexts you create will have the same set of extensions available, or that recreating an existing context will offer the same extensions again.</p>
<p>While it's probably not a massive overhead, this function is not an O(1) operation. Check the extensions you care about after creating the GL context and save that information somewhere instead of calling the function every time you need to know.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>extension</i></dt> 
<dd>the name of the extension to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the extension is supported, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
