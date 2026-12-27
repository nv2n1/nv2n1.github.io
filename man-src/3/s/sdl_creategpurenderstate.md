---
title: "SDL_CreateGPURenderState(3)"
name: "sdl_creategpurenderstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_creategpurenderstate/"
description: "SDL_CreateGPURenderState – Create custom GPU render state."
---

<p>SDL_CreateGPURenderState – Create custom GPU render state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_GPURenderState * SDL_CreateGPURenderState(SDL_Renderer *renderer, const SDL_GPURenderStateCreateInfo *createinfo);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer to use.</dd> 
<dt><i>createinfo</i></dt> 
<dd>a struct describing the GPU render state to create.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a custom GPU render state or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetGPURenderStateFragmentUniforms</b>(3), <b>SDL_SetGPURenderState</b>(3), <b>SDL_DestroyGPURenderState</b>(3)</p>
