---
title: "SDL_QueryGPUFence(3)"
name: "sdl_querygpufence"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_querygpufence/"
description: "SDL_QueryGPUFence – Checks the status of a fence."
---

<p>SDL_QueryGPUFence – Checks the status of a fence.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_QueryGPUFence(
    SDL_GPUDevice *device,
    SDL_GPUFence *fence);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>fence</i></dt> 
<dd>a fence.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the fence is signaled, false if it is not.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SubmitGPUCommandBufferAndAcquireFence</b>(3)</p>
