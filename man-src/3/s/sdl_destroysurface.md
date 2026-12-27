---
title: "SDL_DestroySurface(3)"
name: "sdl_destroysurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroysurface/"
description: "SDL_DestroySurface – Free a surface."
---

<p>SDL_DestroySurface – Free a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
void SDL_DestroySurface(SDL_Surface *surface);</code></pre><h2>DESCRIPTION</h2>
<p>It is safe to pass NULL to this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> to free.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>No other thread should be using the surface when it is freed.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateSurface</b>(3), <b>SDL_CreateSurfaceFrom</b>(3)</p>
