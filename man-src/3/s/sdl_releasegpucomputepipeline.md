---
title: "SDL_ReleaseGPUComputePipeline(3)"
name: "sdl_releasegpucomputepipeline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_releasegpucomputepipeline/"
description: "SDL_ReleaseGPUComputePipeline – Frees the given compute pipeline as soon as it is safe to do so."
---

<p>SDL_ReleaseGPUComputePipeline – Frees the given compute pipeline as soon as it is safe to do so.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_ReleaseGPUComputePipeline(
    SDL_GPUDevice *device,
    SDL_GPUComputePipeline *compute_pipeline);</code></pre><h2>DESCRIPTION</h2>
<p>You must not reference the compute pipeline after calling this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>compute_pipeline</i></dt> 
<dd>a compute pipeline to be destroyed.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
