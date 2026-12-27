---
title: "SDL_HINT_OPENGL_LIBRARY(3)"
name: "sdl_hint_opengl_library"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_opengl_library/"
description: "SDL_HINT_OPENGL_LIBRARY – Specify the OpenGL library to load."
---

<p>SDL_HINT_OPENGL_LIBRARY – Specify the OpenGL library to load.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_OPENGL_LIBRARY "SDL_OPENGL_LIBRARY"</code></pre><h2>DESCRIPTION</h2>
<p>This hint should be set before creating an OpenGL window or creating an OpenGL context. If this hint isn't set, SDL will choose a reasonable default.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
