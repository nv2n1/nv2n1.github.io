---
title: "SDL_HINT_VIDEO_EGL_ALLOW_GETDISPLAY_FALLBACK(3)"
name: "sdl_hint_video_egl_allow_getdisplay_fallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_egl_allow_getdisplay_fallback/"
description: "SDL_HINT_VIDEO_EGL_ALLOW_GETDISPLAY_FALLBACK – If eglGetPlatformDisplay fails, fall back to calling eglGetDisplay."
---

<p>SDL_HINT_VIDEO_EGL_ALLOW_GETDISPLAY_FALLBACK – If eglGetPlatformDisplay fails, fall back to calling eglGetDisplay.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_EGL_ALLOW_GETDISPLAY_FALLBACK "SDL_VIDEO_EGL_ALLOW_GETDISPLAY_FALLBACK"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to one of the following values:</p>
<p>• &quot;0&quot;: Do not fall back to eglGetDisplay.</p>
<p>• &quot;1&quot;: Fall back to eglGetDisplay if eglGetPlatformDisplay fails. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
