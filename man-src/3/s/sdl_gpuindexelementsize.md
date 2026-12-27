---
title: "SDL_GPUIndexElementSize(3)"
name: "sdl_gpuindexelementsize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpuindexelementsize/"
description: "SDL_GPUIndexElementSize – Specifies the size of elements in an index buffer."
---

<p>SDL_GPUIndexElementSize – Specifies the size of elements in an index buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUIndexElementSize
{
    SDL_GPU_INDEXELEMENTSIZE_16BIT, /**&lt; The index elements are 16-bit. */
    SDL_GPU_INDEXELEMENTSIZE_32BIT  /**&lt; The index elements are 32-bit. */
} SDL_GPUIndexElementSize;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUGraphicsPipeline</b>(3)</p>
