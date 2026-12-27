---
title: "SDL_AcquireGPUSwapchainTexture(3)"
name: "sdl_acquiregpuswapchaintexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_acquiregpuswapchaintexture/"
description: "SDL_AcquireGPUSwapchainTexture – Acquire a texture to use in presentation."
---

<p>SDL_AcquireGPUSwapchainTexture – Acquire a texture to use in presentation.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_AcquireGPUSwapchainTexture(
    SDL_GPUCommandBuffer *command_buffer,
    SDL_Window *window,
    SDL_GPUTexture **swapchain_texture,
    Uint32 *swapchain_texture_width,
    Uint32 *swapchain_texture_height);</code></pre><h2>DESCRIPTION</h2>
<p>When a swapchain texture is acquired on a command buffer, it will automatically be submitted for presentation when the command buffer is submitted. The swapchain texture should only be referenced by the command buffer used to acquire it.</p>
<p>This function will fill the swapchain texture handle with NULL if too many frames are in flight. This is not an error. This NULL pointer should not be passed back into SDL. Instead, it should be considered as an indication to wait until the swapchain is available.</p>
<p>If you use this function, it is possible to create a situation where many command buffers are allocated while the rendering context waits for the GPU to catch up, which will cause memory usage to grow. You should use <b>SDL_WaitAndAcquireGPUSwapchainTexture</b>() unless you know what you are doing with timing.</p>
<p>The swapchain texture is managed by the implementation and must not be freed by the user. You MUST NOT call this function from any thread other than the one that created the window.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>command_buffer</i></dt> 
<dd>a command buffer.</dd> 
<dt><i>window</i></dt> 
<dd>a window that has been claimed.</dd> 
<dt><i>swapchain_texture</i></dt> 
<dd>a pointer filled in with a swapchain texture handle.</dd> 
<dt><i>swapchain_texture_width</i></dt> 
<dd>a pointer filled in with the swapchain texture width, may be NULL.</dd> 
<dt><i>swapchain_texture_height</i></dt> 
<dd>a pointer filled in with the swapchain texture height, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called from the thread that created the window.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ClaimWindowForGPUDevice</b>(3), <b>SDL_SubmitGPUCommandBuffer</b>(3), <b>SDL_SubmitGPUCommandBufferAndAcquireFence</b>(3), <b>SDL_CancelGPUCommandBuffer</b>(3), <b>SDL_GetWindowSizeInPixels</b>(3), <b>SDL_WaitForGPUSwapchain</b>(3), <b>SDL_WaitAndAcquireGPUSwapchainTexture</b>(3), <b>SDL_SetGPUAllowedFramesInFlight</b>(3)</p>
