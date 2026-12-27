---
title: "SDL_GPUBlendOp(3)"
name: "sdl_gpublendop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpublendop/"
description: "SDL_GPUBlendOp – Specifies the operator to be used when pixels in a render target are blended with existing pixels in the texture."
---

<p>SDL_GPUBlendOp – Specifies the operator to be used when pixels in a render target are blended with existing pixels in the texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUBlendOp
{
    SDL_GPU_BLENDOP_INVALID,
    SDL_GPU_BLENDOP_ADD,               /**&lt; (source * source_factor) + (destination * destination_factor) */
    SDL_GPU_BLENDOP_SUBTRACT,          /**&lt; (source * source_factor) - (destination * destination_factor) */
    SDL_GPU_BLENDOP_REVERSE_SUBTRACT,  /**&lt; (destination * destination_factor) - (source * source_factor) */
    SDL_GPU_BLENDOP_MIN,               /**&lt; min(source, destination) */
    SDL_GPU_BLENDOP_MAX                /**&lt; max(source, destination) */
} SDL_GPUBlendOp;</code></pre><h2>DESCRIPTION</h2>
<p>The source color is the value written by the fragment shader. The destination color is the value currently existing in the texture.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUGraphicsPipeline</b>(3)</p>
