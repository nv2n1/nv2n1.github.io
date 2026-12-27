---
title: "SDL_BindGPUIndexBuffer(3)"
name: "sdl_bindgpuindexbuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_bindgpuindexbuffer/"
description: "SDL_BindGPUIndexBuffer – Binds an index buffer on a command buffer for use with subsequent draw calls."
---

<p>SDL_BindGPUIndexBuffer – Binds an index buffer on a command buffer for use with subsequent draw calls.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_BindGPUIndexBuffer(
    SDL_GPURenderPass *render_pass,
    const SDL_GPUBufferBinding *binding,
    SDL_GPUIndexElementSize index_element_size);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>render_pass</i></dt> 
<dd>a render pass handle.</dd> 
<dt><i>binding</i></dt> 
<dd>a pointer to a struct containing an index buffer and offset.</dd> 
<dt><i>index_element_size</i></dt> 
<dd>whether the index values in the buffer are 16- or 32-bit.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
