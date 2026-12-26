---
title: "sdl_unlocksurface(3)"
name: "sdl_unlocksurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unlocksurface/"
description: "SDL_UnlockSurface – Release a surface after directly accessing the pixels."
---

<p>SDL_UnlockSurface – Release a surface after directly accessing the pixels.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
void SDL_UnlockSurface(SDL_Surface *surface);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to be unlocked.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function is not thread safe. The locking referred to by this function is making the pixels available for direct access, not thread-safe locking.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_locksurface/">SDL_LockSurface</a></b>(3)</p>
