---
title: "SDL_DestroyGPURenderState(3)"
name: "sdl_destroygpurenderstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroygpurenderstate/"
description: "SDL_DestroyGPURenderState – Destroy custom GPU render state."
---

<p>SDL_DestroyGPURenderState – Destroy custom GPU render state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
void SDL_DestroyGPURenderState(SDL_GPURenderState *state);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>state</i></dt> 
<dd>the state to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPURenderState</b>(3)</p>
