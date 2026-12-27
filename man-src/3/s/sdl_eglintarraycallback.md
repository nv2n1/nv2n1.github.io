---
title: "SDL_EGLIntArrayCallback(3)"
name: "sdl_eglintarraycallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_eglintarraycallback/"
description: "SDL_EGLIntArrayCallback – EGL surface/context attribute initialization callback types."
---

<p>SDL_EGLIntArrayCallback – EGL surface/context attribute initialization callback types.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
typedef SDL_EGLint *(SDLCALL *SDL_EGLIntArrayCallback)(void *userdata, SDL_EGLDisplay display, SDL_EGLConfig config);</code></pre><h2>DESCRIPTION</h2>
<p>This is called when SDL is attempting to create an EGL surface, to let the app add extra attributes to its eglCreateWindowSurface() or eglCreateContext calls.</p>
<p>For convenience, the EGLDisplay and EGLConfig to use are provided to the callback.</p>
<p>The callback should return a pointer to an EGL attribute array terminated with <b>EGL_NONE</b>. If this function returns NULL, the <b>SDL_CreateWindow</b> process will fail gracefully.</p>
<p>The returned pointer should be allocated with <b>SDL_malloc</b>() and will be passed to <b>SDL_free</b>().</p>
<p>The arrays returned by each callback will be appended to the existing attribute arrays defined by SDL.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>an app-controlled pointer that is passed to the callback.</dd> 
<dt><i>display</i></dt> 
<dd>the EGL display to be used.</dd> 
<dt><i>config</i></dt> 
<dd>the EGL config to be used.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a newly-allocated array of attributes, terminated with <b>EGL_NONE</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_EGL_SetAttributeCallbacks</b>(3)</p>
