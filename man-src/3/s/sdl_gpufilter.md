---
title: "SDL_GPUFilter(3)"
name: "sdl_gpufilter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpufilter/"
description: "SDL_GPUFilter – Specifies a filter operation used by a sampler."
---

<p>SDL_GPUFilter – Specifies a filter operation used by a sampler.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUFilter
{
    SDL_GPU_FILTER_NEAREST,  /**&lt; Point filtering. */
    SDL_GPU_FILTER_LINEAR    /**&lt; Linear filtering. */
} SDL_GPUFilter;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUSampler</b>(3)</p>
