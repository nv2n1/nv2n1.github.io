---
title: "SDL_EGL_GetProcAddress(3)"
name: "sdl_egl_getprocaddress"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_egl_getprocaddress/"
description: "SDL_EGL_GetProcAddress – Get an EGL library function by name."
---

<p>SDL_EGL_GetProcAddress – Get an EGL library function by name.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
SDL_FunctionPointer SDL_EGL_GetProcAddress(const char *proc);</code></pre><h2>DESCRIPTION</h2>
<p>If an EGL library is loaded, this function allows applications to get entry points for EGL functions. This is useful to provide to an EGL API and extension loader.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>proc</i></dt> 
<dd>the name of an EGL function.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the named EGL function. The returned pointer should be cast to the appropriate function signature.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_EGL_GetCurrentDisplay</b>(3)</p>
