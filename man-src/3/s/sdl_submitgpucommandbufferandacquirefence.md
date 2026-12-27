---
title: "SDL_SubmitGPUCommandBufferAndAcquireFence(3)"
name: "sdl_submitgpucommandbufferandacquirefence"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_submitgpucommandbufferandacquirefence/"
description: "SDL_SubmitGPUCommandBufferAndAcquireFence – Submits a command buffer so its commands can be processed on the GPU, and acquires a fence associated with the command buffer."
---

<p>SDL_SubmitGPUCommandBufferAndAcquireFence – Submits a command buffer so its commands can be processed on the GPU, and acquires a fence associated with the command buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUFence * SDL_SubmitGPUCommandBufferAndAcquireFence(
    SDL_GPUCommandBuffer *command_buffer);</code></pre><h2>DESCRIPTION</h2>
<p>You must release this fence when it is no longer needed or it will cause a leak. It is invalid to use the command buffer after this is called.</p>
<p>This must be called from the thread the command buffer was acquired on.</p>
<p>All commands in the submission are guaranteed to begin executing before any command in a subsequent submission begins executing.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>command_buffer</i></dt> 
<dd>a command buffer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a fence associated with the command buffer, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AcquireGPUCommandBuffer</b>(3), <b>SDL_WaitAndAcquireGPUSwapchainTexture</b>(3), <b>SDL_AcquireGPUSwapchainTexture</b>(3), <b>SDL_SubmitGPUCommandBuffer</b>(3), <b>SDL_ReleaseGPUFence</b>(3)</p>
