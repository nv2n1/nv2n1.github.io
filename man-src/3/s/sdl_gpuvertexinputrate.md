---
title: "SDL_GPUVertexInputRate(3)"
name: "sdl_gpuvertexinputrate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpuvertexinputrate/"
description: "SDL_GPUVertexInputRate – Specifies the rate at which vertex attributes are pulled from buffers."
---

<p>SDL_GPUVertexInputRate – Specifies the rate at which vertex attributes are pulled from buffers.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUVertexInputRate
{
    SDL_GPU_VERTEXINPUTRATE_VERTEX,   /**&lt; Attribute addressing is a function of the vertex index. */
    SDL_GPU_VERTEXINPUTRATE_INSTANCE  /**&lt; Attribute addressing is a function of the instance index. */
} SDL_GPUVertexInputRate;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUGraphicsPipeline</b>(3)</p>
