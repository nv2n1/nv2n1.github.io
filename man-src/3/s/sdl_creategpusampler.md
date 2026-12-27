---
title: "SDL_CreateGPUSampler(3)"
name: "sdl_creategpusampler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_creategpusampler/"
description: "SDL_CreateGPUSampler – Creates a sampler object to be used when binding textures in a graphics workflow."
---

<p>SDL_CreateGPUSampler – Creates a sampler object to be used when binding textures in a graphics workflow.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUSampler * SDL_CreateGPUSampler(
    SDL_GPUDevice *device,
    const SDL_GPUSamplerCreateInfo *createinfo);</code></pre><h2>DESCRIPTION</h2>
<p>There are optional properties that can be provided through <b>props</b>. These are the supported properties:</p>
<p>• <b>SDL_PROP_GPU_SAMPLER_CREATE_NAME_STRING</b>: a name that can be displayed in debugging tools.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU Context.</dd> 
<dt><i>createinfo</i></dt> 
<dd>a struct describing the state of the sampler to create.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a sampler object on success, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BindGPUVertexSamplers</b>(3), <b>SDL_BindGPUFragmentSamplers</b>(3), <b>SDL_ReleaseGPUSampler</b>(3)</p>
