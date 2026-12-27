---
title: "SDL_MUSTLOCK(3)"
name: "sdl_mustlock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mustlock/"
description: "SDL_MUSTLOCK – Evaluates to true if the surface needs to be locked before access."
---

<p>SDL_MUSTLOCK – Evaluates to true if the surface needs to be locked before access.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
#define SDL_MUSTLOCK(S) (((S)-&gt;flags &amp; SDL_SURFACE_LOCK_NEEDED) == SDL_SURFACE_LOCK_NEEDED)</code></pre><h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
