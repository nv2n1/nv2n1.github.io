---
title: "SDL_AcquireGPUCommandBuffer(3)"
name: "sdl_acquiregpucommandbuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_acquiregpucommandbuffer/"
description: "SDL_AcquireGPUCommandBuffer – Acquire a command buffer."
---

<p>SDL_AcquireGPUCommandBuffer – Acquire a command buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUCommandBuffer * SDL_AcquireGPUCommandBuffer(
    SDL_GPUDevice *device);</code></pre><h2>DESCRIPTION</h2>
<p>This command buffer is managed by the implementation and should not be freed by the user. The command buffer may only be used on the thread it was acquired on. The command buffer should be submitted on the thread it was acquired on.</p>
<p>It is valid to acquire multiple command buffers on the same thread at once. In fact a common design pattern is to acquire two command buffers per frame where one is dedicated to render and compute passes and the other is dedicated to copy passes and other preparatory work such as generating mipmaps. Interleaving commands between the two command buffers reduces the total amount of passes overall which improves rendering performance.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a command buffer, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SubmitGPUCommandBuffer</b>(3), <b>SDL_SubmitGPUCommandBufferAndAcquireFence</b>(3)</p>
