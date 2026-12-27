---
title: "SDL_FlipSurface(3)"
name: "sdl_flipsurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_flipsurface/"
description: "SDL_FlipSurface – Flip a surface vertically or horizontally."
---

<p>SDL_FlipSurface – Flip a surface vertically or horizontally.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_FlipSurface(SDL_Surface *surface, SDL_FlipMode flip);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the surface to flip.</dd> 
<dt><i>flip</i></dt> 
<dd>the direction to flip.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
