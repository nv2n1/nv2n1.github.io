---
title: "SDL_SetGPURenderState(3)"
name: "sdl_setgpurenderstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setgpurenderstate/"
description: "SDL_SetGPURenderState – Set custom GPU render state."
---

<p>SDL_SetGPURenderState – Set custom GPU render state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetGPURenderState(SDL_Renderer *renderer, SDL_GPURenderState *state);</code></pre><h2>DESCRIPTION</h2>
<p>This function sets custom GPU render state for subsequent draw calls. This allows using custom shaders with the GPU renderer.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer to use.</dd> 
<dt><i>state</i></dt> 
<dd>the state to to use, or NULL to clear custom GPU render state.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
