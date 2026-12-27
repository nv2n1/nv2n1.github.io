---
title: "SDL_SurfaceFlags(3)"
name: "sdl_surfaceflags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_surfaceflags/"
description: "SDL_SurfaceFlags – The flags on an SDL_Surface."
---

<p>SDL_SurfaceFlags – The flags on an <b>SDL_Surface</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
typedef Uint32 SDL_SurfaceFlags;
#define SDL_SURFACE_PREALLOCATED    0x00000001u /**&lt; Surface uses preallocated pixel memory */
#define SDL_SURFACE_LOCK_NEEDED     0x00000002u /**&lt; Surface needs to be locked to access pixels */
#define SDL_SURFACE_LOCKED          0x00000004u /**&lt; Surface is currently locked */
#define SDL_SURFACE_SIMD_ALIGNED    0x00000008u /**&lt; Surface uses pixel memory allocated with SDL_aligned_alloc() */</code></pre><h2>DESCRIPTION</h2>
<p>These are generally considered read-only.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
