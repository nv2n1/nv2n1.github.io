---
title: "SDL_SetGPURenderStateFragmentUniforms(3)"
name: "sdl_setgpurenderstatefragmentuniforms"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setgpurenderstatefragmentuniforms/"
description: "SDL_SetGPURenderStateFragmentUniforms – Set fragment shader uniform variables in a custom GPU render state."
---

<p>SDL_SetGPURenderStateFragmentUniforms – Set fragment shader uniform variables in a custom GPU render state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetGPURenderStateFragmentUniforms(SDL_GPURenderState *state, Uint32 slot_index, const void *data, Uint32 length);</code></pre><h2>DESCRIPTION</h2>
<p>The data is copied and will be pushed using <b>SDL_PushGPUFragmentUniformData</b>() during draw call execution.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>state</i></dt> 
<dd>the state to modify.</dd> 
<dt><i>slot_index</i></dt> 
<dd>the fragment uniform slot to push data to.</dd> 
<dt><i>data</i></dt> 
<dd>client data to write.</dd> 
<dt><i>length</i></dt> 
<dd>the length of the data to write.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should be called on the thread that created the renderer.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
