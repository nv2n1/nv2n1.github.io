---
title: "SDL_PushGPUComputeUniformData(3)"
name: "sdl_pushgpucomputeuniformdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pushgpucomputeuniformdata/"
description: "SDL_PushGPUComputeUniformData – Pushes data to a uniform slot on the command buffer."
---

<p>SDL_PushGPUComputeUniformData – Pushes data to a uniform slot on the command buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_PushGPUComputeUniformData(
    SDL_GPUCommandBuffer *command_buffer,
    Uint32 slot_index,
    const void *data,
    Uint32 length);</code></pre><h2>DESCRIPTION</h2>
<p>Subsequent draw calls in this command buffer will use this uniform data.</p>
<p>The data being pushed must respect std140 layout conventions. In practical terms this means you must ensure that vec3 and vec4 fields are 16-byte aligned.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>command_buffer</i></dt> 
<dd>a command buffer.</dd> 
<dt><i>slot_index</i></dt> 
<dd>the uniform slot to push data to.</dd> 
<dt><i>data</i></dt> 
<dd>client data to write.</dd> 
<dt><i>length</i></dt> 
<dd>the length of the data to write.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
