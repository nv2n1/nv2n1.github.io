---
title: "SDL_EGLAttribArrayCallback(3)"
name: "sdl_eglattribarraycallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_eglattribarraycallback/"
description: "SDL_EGLAttribArrayCallback – EGL platform attribute initialization callback."
---

<p>SDL_EGLAttribArrayCallback – EGL platform attribute initialization callback.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
typedef SDL_EGLAttrib *(SDLCALL *SDL_EGLAttribArrayCallback)(void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>This is called when SDL is attempting to create an EGL context, to let the app add extra attributes to its eglGetPlatformDisplay() call.</p>
<p>The callback should return a pointer to an EGL attribute array terminated with <b>EGL_NONE</b>. If this function returns NULL, the <b>SDL_CreateWindow</b> process will fail gracefully.</p>
<p>The returned pointer should be allocated with <b>SDL_malloc</b>() and will be passed to <b>SDL_free</b>().</p>
<p>The arrays returned by each callback will be appended to the existing attribute arrays defined by SDL.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>an app-controlled pointer that is passed to the callback.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a newly-allocated array of attributes, terminated with <b>EGL_NONE</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_EGL_SetAttributeCallbacks</b>(3)</p>
