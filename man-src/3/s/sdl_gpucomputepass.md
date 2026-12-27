---
title: "SDL_GPUComputePass(3)"
name: "sdl_gpucomputepass"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpucomputepass/"
description: "SDL_GPUComputePass – An opaque handle representing a compute pass."
---

<p>SDL_GPUComputePass – An opaque handle representing a compute pass.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUComputePass SDL_GPUComputePass;</code></pre><h2>DESCRIPTION</h2>
<p>This handle is transient and should not be held or referenced after <b>SDL_EndGPUComputePass</b> is called.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BeginGPUComputePass</b>(3), <b>SDL_EndGPUComputePass</b>(3)</p>
