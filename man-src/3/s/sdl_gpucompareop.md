---
title: "SDL_GPUCompareOp(3)"
name: "sdl_gpucompareop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpucompareop/"
description: "SDL_GPUCompareOp – Specifies a comparison operator for depth, stencil and sampler operations."
---

<p>SDL_GPUCompareOp – Specifies a comparison operator for depth, stencil and sampler operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUCompareOp
{
    SDL_GPU_COMPAREOP_INVALID,
    SDL_GPU_COMPAREOP_NEVER,             /**&lt; The comparison always evaluates false. */
    SDL_GPU_COMPAREOP_LESS,              /**&lt; The comparison evaluates reference &lt; test. */
    SDL_GPU_COMPAREOP_EQUAL,             /**&lt; The comparison evaluates reference == test. */
    SDL_GPU_COMPAREOP_LESS_OR_EQUAL,     /**&lt; The comparison evaluates reference &lt;= test. */
    SDL_GPU_COMPAREOP_GREATER,           /**&lt; The comparison evaluates reference &gt; test. */
    SDL_GPU_COMPAREOP_NOT_EQUAL,         /**&lt; The comparison evaluates reference != test. */
    SDL_GPU_COMPAREOP_GREATER_OR_EQUAL,  /**&lt; The comparison evaluates reference &gt;= test. */
    SDL_GPU_COMPAREOP_ALWAYS             /**&lt; The comparison always evaluates true. */
} SDL_GPUCompareOp;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUGraphicsPipeline</b>(3)</p>
