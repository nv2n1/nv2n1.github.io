---
title: "SDL_CreateGPUComputePipeline(3)"
name: "sdl_creategpucomputepipeline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_creategpucomputepipeline/"
description: "SDL_CreateGPUComputePipeline – Creates a pipeline object to be used in a compute workflow."
---

<p>SDL_CreateGPUComputePipeline – Creates a pipeline object to be used in a compute workflow.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUComputePipeline * SDL_CreateGPUComputePipeline(
    SDL_GPUDevice *device,
    const SDL_GPUComputePipelineCreateInfo *createinfo);</code></pre><h2>DESCRIPTION</h2>
<p>Shader resource bindings must be authored to follow a particular order depending on the shader format.</p>
<p>For SPIR-V shaders, use the following resource sets:</p>
<p>• 0: Sampled textures, followed by read-only storage textures, followed by read-only storage buffers</p>
<p>• 1: Read-write storage textures, followed by read-write storage buffers</p>
<p>• 2: Uniform buffers</p>
<p>For DXBC and DXIL shaders, use the following register order:</p>
<p>• (t[n], space0): Sampled textures, followed by read-only storage textures, followed by read-only storage buffers</p>
<p>• (u[n], space1): Read-write storage textures, followed by read-write storage buffers</p>
<p>• (b[n], space2): Uniform buffers</p>
<p>For MSL/metallib, use the following order:</p>
<p>• [[buffer]]: Uniform buffers, followed by read-only storage buffers, followed by read-write storage buffers</p>
<p>• [[texture]]: Sampled textures, followed by read-only storage textures, followed by read-write storage textures</p>
<p>There are optional properties that can be provided through <b>props</b>. These are the supported properties:</p>
<p>• <b>SDL_PROP_GPU_COMPUTEPIPELINE_CREATE_NAME_STRING</b>: a name that can be displayed in debugging tools.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU Context.</dd> 
<dt><i>createinfo</i></dt> 
<dd>a struct describing the state of the compute pipeline to create.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a compute pipeline object on success, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BindGPUComputePipeline</b>(3), <b>SDL_ReleaseGPUComputePipeline</b>(3)</p>
