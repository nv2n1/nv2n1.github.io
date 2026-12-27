---
title: "SDL_WaitForGPUSwapchain(3)"
name: "sdl_waitforgpuswapchain"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_waitforgpuswapchain/"
description: "SDL_WaitForGPUSwapchain – Blocks the thread until a swapchain texture is available to be acquired."
---

<p>SDL_WaitForGPUSwapchain – Blocks the thread until a swapchain texture is available to be acquired.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_WaitForGPUSwapchain(
    SDL_GPUDevice *device,
    SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>window</i></dt> 
<dd>a window that has been claimed.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called from the thread that created the window.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AcquireGPUSwapchainTexture</b>(3), <b>SDL_WaitAndAcquireGPUSwapchainTexture</b>(3), <b>SDL_SetGPUAllowedFramesInFlight</b>(3)</p>
