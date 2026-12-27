---
title: "SDL_GPUSwapchainComposition(3)"
name: "sdl_gpuswapchaincomposition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpuswapchaincomposition/"
description: "SDL_GPUSwapchainComposition – Specifies the texture format and colorspace of the swapchain textures."
---

<p>SDL_GPUSwapchainComposition – Specifies the texture format and colorspace of the swapchain textures.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUSwapchainComposition
{
    SDL_GPU_SWAPCHAINCOMPOSITION_SDR,
    SDL_GPU_SWAPCHAINCOMPOSITION_SDR_LINEAR,
    SDL_GPU_SWAPCHAINCOMPOSITION_HDR_EXTENDED_LINEAR,
    SDL_GPU_SWAPCHAINCOMPOSITION_HDR10_ST2084
} SDL_GPUSwapchainComposition;</code></pre><h2>DESCRIPTION</h2>
<p>SDR will always be supported. Other compositions may not be supported on certain systems.</p>
<p>It is recommended to query <b>SDL_WindowSupportsGPUSwapchainComposition</b> after claiming the window if you wish to change the swapchain composition from SDR.</p>
<p>• SDR: B8G8R8A8 or R8G8B8A8 swapchain. Pixel values are in sRGB encoding.</p>
<p>• SDR_LINEAR: B8G8R8A8_SRGB or R8G8B8A8_SRGB swapchain. Pixel values are stored in memory in sRGB encoding but accessed in shaders in &quot;linear sRGB&quot; encoding which is sRGB but with a linear transfer function.</p>
<p>• HDR_EXTENDED_LINEAR: R16G16B16A16_FLOAT swapchain. Pixel values are in extended linear sRGB encoding and permits values outside of the [0, 1] range.</p>
<p>• HDR10_ST2084: A2R10G10B10 or A2B10G10R10 swapchain. Pixel values are in BT.2020 ST2084 (PQ) encoding.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetGPUSwapchainParameters</b>(3), <b>SDL_WindowSupportsGPUSwapchainComposition</b>(3), <b>SDL_WaitAndAcquireGPUSwapchainTexture</b>(3)</p>
