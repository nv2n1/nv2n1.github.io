---
title: "SDL_GPULoadOp(3)"
name: "sdl_gpuloadop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpuloadop/"
description: "SDL_GPULoadOp – Specifies how the contents of a texture attached to a render pass are treated at the beginning of the render pass."
---

<p>SDL_GPULoadOp – Specifies how the contents of a texture attached to a render pass are treated at the beginning of the render pass.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPULoadOp
{
    SDL_GPU_LOADOP_LOAD,      /**&lt; The previous contents of the texture will be preserved. */
    SDL_GPU_LOADOP_CLEAR,     /**&lt; The contents of the texture will be cleared to a color. */
    SDL_GPU_LOADOP_DONT_CARE  /**&lt; The previous contents of the texture need not be preserved. The contents will be undefined. */
} SDL_GPULoadOp;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BeginGPURenderPass</b>(3)</p>
