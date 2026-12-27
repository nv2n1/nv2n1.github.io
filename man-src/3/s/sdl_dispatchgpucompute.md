---
title: "SDL_DispatchGPUCompute(3)"
name: "sdl_dispatchgpucompute"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_dispatchgpucompute/"
description: "SDL_DispatchGPUCompute – Dispatches compute work."
---

<p>SDL_DispatchGPUCompute – Dispatches compute work.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_DispatchGPUCompute(
    SDL_GPUComputePass *compute_pass,
    Uint32 groupcount_x,
    Uint32 groupcount_y,
    Uint32 groupcount_z);</code></pre><h2>DESCRIPTION</h2>
<p>You must not call this function before binding a compute pipeline.</p>
<p>A VERY IMPORTANT NOTE If you dispatch multiple times in a compute pass, and the dispatches write to the same resource region as each other, there is no guarantee of which order the writes will occur. If the write order matters, you MUST end the compute pass and begin another one.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>compute_pass</i></dt> 
<dd>a compute pass handle.</dd> 
<dt><i>groupcount_x</i></dt> 
<dd>number of local workgroups to dispatch in the X dimension.</dd> 
<dt><i>groupcount_y</i></dt> 
<dd>number of local workgroups to dispatch in the Y dimension.</dd> 
<dt><i>groupcount_z</i></dt> 
<dd>number of local workgroups to dispatch in the Z dimension.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
