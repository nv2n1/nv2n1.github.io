---
title: "SDL_ReleaseGPUFence(3)"
name: "sdl_releasegpufence"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_releasegpufence/"
description: "SDL_ReleaseGPUFence – Releases a fence obtained from SDL_SubmitGPUCommandBufferAndAcquireFence."
---

<p>SDL_ReleaseGPUFence – Releases a fence obtained from <b>SDL_SubmitGPUCommandBufferAndAcquireFence</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_ReleaseGPUFence(
    SDL_GPUDevice *device,
    SDL_GPUFence *fence);</code></pre><h2>DESCRIPTION</h2>
<p>You must not reference the fence after calling this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>fence</i></dt> 
<dd>a fence.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SubmitGPUCommandBufferAndAcquireFence</b>(3)</p>
