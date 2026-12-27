---
title: "SDL_HINT_EGL_LIBRARY(3)"
name: "sdl_hint_egl_library"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_egl_library/"
description: "SDL_HINT_EGL_LIBRARY – Specify the EGL library to load."
---

<p>SDL_HINT_EGL_LIBRARY – Specify the EGL library to load.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_EGL_LIBRARY "SDL_EGL_LIBRARY"</code></pre><h2>DESCRIPTION</h2>
<p>This hint should be set before creating an OpenGL window or creating an OpenGL context. This hint is only considered if SDL is using EGL to manage OpenGL contexts. If this hint isn't set, SDL will choose a reasonable default.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
