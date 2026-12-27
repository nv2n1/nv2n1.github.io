---
title: "SDL_WaitAndAcquireGPUSwapchainTexture(3)"
name: "sdl_waitandacquiregpuswapchaintexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_waitandacquiregpuswapchaintexture/"
description: "SDL_WaitAndAcquireGPUSwapchainTexture – Blocks the thread until a swapchain texture is available to be acquired, and then acquires it."
---

<p>SDL_WaitAndAcquireGPUSwapchainTexture – Blocks the thread until a swapchain texture is available to be acquired, and then acquires it.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_WaitAndAcquireGPUSwapchainTexture(
    SDL_GPUCommandBuffer *command_buffer,
    SDL_Window *window,
    SDL_GPUTexture **swapchain_texture,
    Uint32 *swapchain_texture_width,
    Uint32 *swapchain_texture_height);</code></pre><h2>DESCRIPTION</h2>
<p>When a swapchain texture is acquired on a command buffer, it will automatically be submitted for presentation when the command buffer is submitted. The swapchain texture should only be referenced by the command buffer used to acquire it. It is an error to call <b>SDL_CancelGPUCommandBuffer</b>() after a swapchain texture is acquired.</p>
<p>This function can fill the swapchain texture handle with NULL in certain cases, for example if the window is minimized. This is not an error. You should always make sure to check whether the pointer is NULL before actually using it.</p>
<p>The swapchain texture is managed by the implementation and must not be freed by the user. You MUST NOT call this function from any thread other than the one that created the window.</p>
<p>The swapchain texture is write-only and cannot be used as a sampler or for another reading operation.</p>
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
<p><b>SDL_SubmitGPUCommandBuffer</b>(3), <b>SDL_SubmitGPUCommandBufferAndAcquireFence</b>(3), <b>SDL_AcquireGPUSwapchainTexture</b>(3)</p>
