---
title: "SDL_CancelGPUCommandBuffer(3)"
name: "sdl_cancelgpucommandbuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_cancelgpucommandbuffer/"
description: "SDL_CancelGPUCommandBuffer – Cancels a command buffer."
---

<p>SDL_CancelGPUCommandBuffer – Cancels a command buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_CancelGPUCommandBuffer(
    SDL_GPUCommandBuffer *command_buffer);</code></pre><h2>DESCRIPTION</h2>
<p>None of the enqueued commands are executed.</p>
<p>It is an error to call this function after a swapchain texture has been acquired.</p>
<p>This must be called from the thread the command buffer was acquired on.</p>
<p>You must not reference the command buffer after calling this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>command_buffer</i></dt> 
<dd>a command buffer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_WaitAndAcquireGPUSwapchainTexture</b>(3), <b>SDL_AcquireGPUCommandBuffer</b>(3), <b>SDL_AcquireGPUSwapchainTexture</b>(3)</p>
