---
title: "SDL_GetGPUSwapchainTextureFormat(3)"
name: "sdl_getgpuswapchaintextureformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgpuswapchaintextureformat/"
description: "SDL_GetGPUSwapchainTextureFormat – Obtains the texture format of the swapchain for the given window."
---

<p>SDL_GetGPUSwapchainTextureFormat – Obtains the texture format of the swapchain for the given window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUTextureFormat SDL_GetGPUSwapchainTextureFormat(
    SDL_GPUDevice *device,
    SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>Note that this format can change if the swapchain parameters change.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>window</i></dt> 
<dd>an <b>SDL_Window</b> that has been claimed.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the texture format of the swapchain.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
