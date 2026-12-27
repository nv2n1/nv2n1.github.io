---
title: "SDL_DestroyRenderer(3)"
name: "sdl_destroyrenderer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroyrenderer/"
description: "SDL_DestroyRenderer – Destroy the rendering context for a window and free all associated textures."
---

<p>SDL_DestroyRenderer – Destroy the rendering context for a window and free all associated textures.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
void SDL_DestroyRenderer(SDL_Renderer *renderer);</code></pre><h2>DESCRIPTION</h2>
<p>This should be called before destroying the associated window.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateRenderer</b>(3)</p>
