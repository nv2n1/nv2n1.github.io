---
title: "SDL_GPUCommandBuffer(3)"
name: "sdl_gpucommandbuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpucommandbuffer/"
description: "SDL_GPUCommandBuffer – An opaque handle representing a command buffer."
---

<p>SDL_GPUCommandBuffer – An opaque handle representing a command buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUCommandBuffer SDL_GPUCommandBuffer;</code></pre><h2>DESCRIPTION</h2>
<p>Most state is managed via command buffers. When setting state using a command buffer, that state is local to the command buffer.</p>
<p>Commands only begin execution on the GPU once <b>SDL_SubmitGPUCommandBuffer</b> is called. Once the command buffer is submitted, it is no longer valid to use it.</p>
<p>Command buffers are executed in submission order. If you submit command buffer A and then command buffer B all commands in A will begin executing before any command in B begins executing.</p>
<p>In multi-threading scenarios, you should only access a command buffer on the thread you acquired it from.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AcquireGPUCommandBuffer</b>(3), <b>SDL_SubmitGPUCommandBuffer</b>(3), <b>SDL_SubmitGPUCommandBufferAndAcquireFence</b>(3)</p>
