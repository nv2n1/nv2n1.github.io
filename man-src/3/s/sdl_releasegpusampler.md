---
title: "SDL_ReleaseGPUSampler(3)"
name: "sdl_releasegpusampler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_releasegpusampler/"
description: "SDL_ReleaseGPUSampler – Frees the given sampler as soon as it is safe to do so."
---

<p>SDL_ReleaseGPUSampler – Frees the given sampler as soon as it is safe to do so.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_ReleaseGPUSampler(
    SDL_GPUDevice *device,
    SDL_GPUSampler *sampler);</code></pre><h2>DESCRIPTION</h2>
<p>You must not reference the sampler after calling this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>sampler</i></dt> 
<dd>a sampler to be destroyed.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
