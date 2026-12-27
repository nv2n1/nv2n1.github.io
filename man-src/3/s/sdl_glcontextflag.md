---
title: "SDL_GLContextFlag(3)"
name: "sdl_glcontextflag"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_glcontextflag/"
description: "SDL_GLContextFlag – Possible flags to be set for the SDL_GL_CONTEXT_FLAGS attribute."
---

<p>SDL_GLContextFlag – Possible flags to be set for the <b>SDL_GL_CONTEXT_FLAGS</b> attribute.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
typedef Uint32 SDL_GLContextFlag;
#define SDL_GL_CONTEXT_DEBUG_FLAG              0x0001
#define SDL_GL_CONTEXT_FORWARD_COMPATIBLE_FLAG 0x0002
#define SDL_GL_CONTEXT_ROBUST_ACCESS_FLAG      0x0004
#define SDL_GL_CONTEXT_RESET_ISOLATION_FLAG    0x0008</code></pre><h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
