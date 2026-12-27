---
title: "SDL_EGL_SetAttributeCallbacks(3)"
name: "sdl_egl_setattributecallbacks"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_egl_setattributecallbacks/"
description: "SDL_EGL_SetAttributeCallbacks – Sets the callbacks for defining custom EGLAttrib arrays for EGL initialization."
---

<p>SDL_EGL_SetAttributeCallbacks – Sets the callbacks for defining custom EGLAttrib arrays for EGL initialization.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
void SDL_EGL_SetAttributeCallbacks(SDL_EGLAttribArrayCallback platformAttribCallback,
                                   SDL_EGLIntArrayCallback surfaceAttribCallback,
                                   SDL_EGLIntArrayCallback contextAttribCallback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>Callbacks that aren't needed can be set to NULL.</p>
<p>NOTE: These callback pointers will be reset after <b>SDL_GL_ResetAttributes</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>platformAttribCallback</i></dt> 
<dd>callback for attributes to pass to eglGetPlatformDisplay. May be NULL.</dd> 
<dt><i>surfaceAttribCallback</i></dt> 
<dd>callback for attributes to pass to eglCreateSurface. May be NULL.</dd> 
<dt><i>contextAttribCallback</i></dt> 
<dd>callback for attributes to pass to eglCreateContext. May be NULL.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer that is passed to the callbacks.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
