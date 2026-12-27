---
title: "SDL_HINT_VIDEO_FORCE_EGL(3)"
name: "sdl_hint_video_force_egl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_force_egl/"
description: "SDL_HINT_VIDEO_FORCE_EGL – A variable controlling whether the OpenGL context should be created with EGL."
---

<p>SDL_HINT_VIDEO_FORCE_EGL – A variable controlling whether the OpenGL context should be created with EGL.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_FORCE_EGL "SDL_VIDEO_FORCE_EGL"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Use platform-specific GL context creation API (GLX, WGL, CGL, etc). (default)</p>
<p>• &quot;1&quot;: Use EGL</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
