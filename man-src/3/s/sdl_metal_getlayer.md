---
title: "SDL_Metal_GetLayer(3)"
name: "sdl_metal_getlayer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_metal_getlayer/"
description: "SDL_Metal_GetLayer – Get a pointer to the backing CAMetalLayer for the given view."
---

<p>SDL_Metal_GetLayer – Get a pointer to the backing CAMetalLayer for the given view.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_metal.h&gt;
void * SDL_Metal_GetLayer(SDL_MetalView view);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>view</i></dt> 
<dd>the <b>SDL_MetalView</b> object.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
