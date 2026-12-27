---
title: "SDL_BindGPUVertexSamplers(3)"
name: "sdl_bindgpuvertexsamplers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_bindgpuvertexsamplers/"
description: "SDL_BindGPUVertexSamplers – Binds texture-sampler pairs for use on the vertex shader."
---

<p>SDL_BindGPUVertexSamplers – Binds texture-sampler pairs for use on the vertex shader.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_BindGPUVertexSamplers(
    SDL_GPURenderPass *render_pass,
    Uint32 first_slot,
    const SDL_GPUTextureSamplerBinding *texture_sampler_bindings,
    Uint32 num_bindings);</code></pre><h2>DESCRIPTION</h2>
<p>The textures must have been created with <b>SDL_GPU_TEXTUREUSAGE_SAMPLER</b>.</p>
<p>Be sure your shader is set up according to the requirements documented in <b>SDL_CreateGPUShader</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>render_pass</i></dt> 
<dd>a render pass handle.</dd> 
<dt><i>first_slot</i></dt> 
<dd>the vertex sampler slot to begin binding from.</dd> 
<dt><i>texture_sampler_bindings</i></dt> 
<dd>an array of texture-sampler binding structs.</dd> 
<dt><i>num_bindings</i></dt> 
<dd>the number of texture-sampler pairs to bind from the array.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUShader</b>(3)</p>
