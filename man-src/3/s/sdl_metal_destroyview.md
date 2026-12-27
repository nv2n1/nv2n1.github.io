---
title: "SDL_Metal_DestroyView(3)"
name: "sdl_metal_destroyview"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_metal_destroyview/"
description: "SDL_Metal_DestroyView – Destroy an existing SDL_MetalView object."
---

<p>SDL_Metal_DestroyView – Destroy an existing <b>SDL_MetalView</b> object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_metal.h&gt;
void SDL_Metal_DestroyView(SDL_MetalView view);</code></pre><h2>DESCRIPTION</h2>
<p>This should be called before <b>SDL_DestroyWindow</b>, if <b>SDL_Metal_CreateView</b> was called after <b>SDL_CreateWindow</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>view</i></dt> 
<dd>the <b>SDL_MetalView</b> object.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_Metal_CreateView</b>(3)</p>
