---
title: "SDL_WindowSupportsGPUSwapchainComposition(3)"
name: "sdl_windowsupportsgpuswapchaincomposition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_windowsupportsgpuswapchaincomposition/"
description: "SDL_WindowSupportsGPUSwapchainComposition – Determines whether a swapchain composition is supported by the window."
---

<p>SDL_WindowSupportsGPUSwapchainComposition – Determines whether a swapchain composition is supported by the window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_WindowSupportsGPUSwapchainComposition(
    SDL_GPUDevice *device,
    SDL_Window *window,
    SDL_GPUSwapchainComposition swapchain_composition);</code></pre><h2>DESCRIPTION</h2>
<p>The window must be claimed before calling this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>window</i></dt> 
<dd>an <b>SDL_Window</b>.  </dd> 
<dt><i>swapchain_composition</i></dt> 
<dd>the swapchain composition to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if supported, false if unsupported.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ClaimWindowForGPUDevice</b>(3)</p>
