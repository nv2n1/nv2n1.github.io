---
title: "SDL_GPUCullMode(3)"
name: "sdl_gpucullmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpucullmode/"
description: "SDL_GPUCullMode – Specifies the facing direction in which triangle faces will be culled."
---

<p>SDL_GPUCullMode – Specifies the facing direction in which triangle faces will be culled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUCullMode
{
    SDL_GPU_CULLMODE_NONE,   /**&lt; No triangles are culled. */
    SDL_GPU_CULLMODE_FRONT,  /**&lt; Front-facing triangles are culled. */
    SDL_GPU_CULLMODE_BACK    /**&lt; Back-facing triangles are culled. */
} SDL_GPUCullMode;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUGraphicsPipeline</b>(3)</p>
