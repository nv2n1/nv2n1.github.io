---
title: "SDL_EndGPUComputePass(3)"
name: "sdl_endgpucomputepass"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_endgpucomputepass/"
description: "SDL_EndGPUComputePass – Ends the current compute pass."
---

<p>SDL_EndGPUComputePass – Ends the current compute pass.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_EndGPUComputePass(
    SDL_GPUComputePass *compute_pass);</code></pre><h2>DESCRIPTION</h2>
<p>All bound compute state on the command buffer is unset. The compute pass handle is now invalid.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>compute_pass</i></dt> 
<dd>a compute pass handle.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
