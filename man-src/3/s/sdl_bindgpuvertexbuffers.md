---
title: "SDL_BindGPUVertexBuffers(3)"
name: "sdl_bindgpuvertexbuffers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_bindgpuvertexbuffers/"
description: "SDL_BindGPUVertexBuffers – Binds vertex buffers on a command buffer for use with subsequent draw calls."
---

<p>SDL_BindGPUVertexBuffers – Binds vertex buffers on a command buffer for use with subsequent draw calls.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_BindGPUVertexBuffers(
    SDL_GPURenderPass *render_pass,
    Uint32 first_slot,
    const SDL_GPUBufferBinding *bindings,
    Uint32 num_bindings);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>render_pass</i></dt> 
<dd>a render pass handle.</dd> 
<dt><i>first_slot</i></dt> 
<dd>the vertex buffer slot to begin binding from.</dd> 
<dt><i>bindings</i></dt> 
<dd>an array of <b>SDL_GPUBufferBinding</b> structs containing vertex buffers and offset values.</dd> 
<dt><i>num_bindings</i></dt> 
<dd>the number of bindings in the bindings array.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
