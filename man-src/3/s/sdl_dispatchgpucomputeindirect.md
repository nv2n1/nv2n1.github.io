---
title: "SDL_DispatchGPUComputeIndirect(3)"
name: "sdl_dispatchgpucomputeindirect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_dispatchgpucomputeindirect/"
description: "SDL_DispatchGPUComputeIndirect – Dispatches compute work with parameters set from a buffer."
---

<p>SDL_DispatchGPUComputeIndirect – Dispatches compute work with parameters set from a buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_DispatchGPUComputeIndirect(
    SDL_GPUComputePass *compute_pass,
    SDL_GPUBuffer *buffer,
    Uint32 offset);</code></pre><h2>DESCRIPTION</h2>
<p>The buffer layout should match the layout of <b>SDL_GPUIndirectDispatchCommand</b>. You must not call this function before binding a compute pipeline.</p>
<p>A VERY IMPORTANT NOTE If you dispatch multiple times in a compute pass, and the dispatches write to the same resource region as each other, there is no guarantee of which order the writes will occur. If the write order matters, you MUST end the compute pass and begin another one.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>compute_pass</i></dt> 
<dd>a compute pass handle.</dd> 
<dt><i>buffer</i></dt> 
<dd>a buffer containing dispatch parameters.</dd> 
<dt><i>offset</i></dt> 
<dd>the offset to start reading from the dispatch buffer.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
