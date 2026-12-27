---
title: "SDL_GLProfile(3)"
name: "sdl_glprofile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_glprofile/"
description: "SDL_GLProfile – Possible values to be set for the SDL_GL_CONTEXT_PROFILE_MASK attribute."
---

<p>SDL_GLProfile – Possible values to be set for the <b>SDL_GL_CONTEXT_PROFILE_MASK</b> attribute.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
typedef Uint32 SDL_GLProfile;
#define SDL_GL_CONTEXT_PROFILE_CORE           0x0001  /**&lt; OpenGL Core Profile context */
#define SDL_GL_CONTEXT_PROFILE_COMPATIBILITY  0x0002  /**&lt; OpenGL Compatibility Profile context */
#define SDL_GL_CONTEXT_PROFILE_ES             0x0004  /**&lt; GLX_CONTEXT_ES2_PROFILE_BIT_EXT */</code></pre><h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
