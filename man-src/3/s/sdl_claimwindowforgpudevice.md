---
title: "SDL_ClaimWindowForGPUDevice(3)"
name: "sdl_claimwindowforgpudevice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_claimwindowforgpudevice/"
description: "SDL_ClaimWindowForGPUDevice – Claims a window, creating a swapchain structure for it."
---

<p>SDL_ClaimWindowForGPUDevice – Claims a window, creating a swapchain structure for it.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_ClaimWindowForGPUDevice(
    SDL_GPUDevice *device,
    SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>This must be called before <b>SDL_AcquireGPUSwapchainTexture</b> is called using the window. You should only call this function from the thread that created the window.</p>
<p>The swapchain will be created with <b>SDL_GPU_SWAPCHAINCOMPOSITION_SDR</b> and <b>SDL_GPU_PRESENTMODE_VSYNC</b>. If you want to have different swapchain parameters, you must call <b>SDL_SetGPUSwapchainParameters</b> after claiming the window.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>window</i></dt> 
<dd>an <b>SDL_Window</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called from the thread that created the window.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_WaitAndAcquireGPUSwapchainTexture</b>(3), <b>SDL_ReleaseWindowFromGPUDevice</b>(3), <b>SDL_WindowSupportsGPUPresentMode</b>(3), <b>SDL_WindowSupportsGPUSwapchainComposition</b>(3)</p>
