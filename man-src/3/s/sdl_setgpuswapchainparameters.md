---
title: "SDL_SetGPUSwapchainParameters(3)"
name: "sdl_setgpuswapchainparameters"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setgpuswapchainparameters/"
description: "SDL_SetGPUSwapchainParameters – Changes the swapchain parameters for the given claimed window."
---

<p>SDL_SetGPUSwapchainParameters – Changes the swapchain parameters for the given claimed window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_SetGPUSwapchainParameters(
    SDL_GPUDevice *device,
    SDL_Window *window,
    SDL_GPUSwapchainComposition swapchain_composition,
    SDL_GPUPresentMode present_mode);</code></pre><h2>DESCRIPTION</h2>
<p>This function will fail if the requested present mode or swapchain composition are unsupported by the device. Check if the parameters are supported via <b>SDL_WindowSupportsGPUPresentMode</b> / <b>SDL_WindowSupportsGPUSwapchainComposition</b> prior to calling this function.</p>
<p><b>SDL_GPU_PRESENTMODE_VSYNC</b> with <b>SDL_GPU_SWAPCHAINCOMPOSITION_SDR</b> is always supported.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>window</i></dt> 
<dd>an <b>SDL_Window</b> that has been claimed.</dd> 
<dt><i>swapchain_composition</i></dt> 
<dd>the desired composition of the swapchain.</dd> 
<dt><i>present_mode</i></dt> 
<dd>the desired present mode for the swapchain.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if successful, false on error; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_WindowSupportsGPUPresentMode</b>(3), <b>SDL_WindowSupportsGPUSwapchainComposition</b>(3)</p>
