---
title: "SDL_BindGPUComputePipeline(3)"
name: "sdl_bindgpucomputepipeline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_bindgpucomputepipeline/"
description: "SDL_BindGPUComputePipeline – Binds a compute pipeline on a command buffer for use in compute dispatch."
---

<p>SDL_BindGPUComputePipeline – Binds a compute pipeline on a command buffer for use in compute dispatch.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_BindGPUComputePipeline(
    SDL_GPUComputePass *compute_pass,
    SDL_GPUComputePipeline *compute_pipeline);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>compute_pass</i></dt> 
<dd>a compute pass handle.</dd> 
<dt><i>compute_pipeline</i></dt> 
<dd>a compute pipeline to bind.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
