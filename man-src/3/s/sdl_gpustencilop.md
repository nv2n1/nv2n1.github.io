---
title: "SDL_GPUStencilOp(3)"
name: "sdl_gpustencilop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpustencilop/"
description: "SDL_GPUStencilOp – Specifies what happens to a stored stencil value if stencil tests fail or pass."
---

<p>SDL_GPUStencilOp – Specifies what happens to a stored stencil value if stencil tests fail or pass.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUStencilOp
{
    SDL_GPU_STENCILOP_INVALID,
    SDL_GPU_STENCILOP_KEEP,                 /**&lt; Keeps the current value. */
    SDL_GPU_STENCILOP_ZERO,                 /**&lt; Sets the value to 0. */
    SDL_GPU_STENCILOP_REPLACE,              /**&lt; Sets the value to reference. */
    SDL_GPU_STENCILOP_INCREMENT_AND_CLAMP,  /**&lt; Increments the current value and clamps to the maximum value. */
    SDL_GPU_STENCILOP_DECREMENT_AND_CLAMP,  /**&lt; Decrements the current value and clamps to 0. */
    SDL_GPU_STENCILOP_INVERT,               /**&lt; Bitwise-inverts the current value. */
    SDL_GPU_STENCILOP_INCREMENT_AND_WRAP,   /**&lt; Increments the current value and wraps back to 0. */
    SDL_GPU_STENCILOP_DECREMENT_AND_WRAP    /**&lt; Decrements the current value and wraps to the maximum value. */
} SDL_GPUStencilOp;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUGraphicsPipeline</b>(3)</p>
