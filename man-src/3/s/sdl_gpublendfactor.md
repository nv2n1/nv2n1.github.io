---
title: "SDL_GPUBlendFactor(3)"
name: "sdl_gpublendfactor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpublendfactor/"
description: "SDL_GPUBlendFactor – Specifies a blending factor to be used when pixels in a render target are blended with existing pixels in the texture."
---

<p>SDL_GPUBlendFactor – Specifies a blending factor to be used when pixels in a render target are blended with existing pixels in the texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUBlendFactor
{
    SDL_GPU_BLENDFACTOR_INVALID,
    SDL_GPU_BLENDFACTOR_ZERO,                      /**&lt; 0 */
    SDL_GPU_BLENDFACTOR_ONE,                       /**&lt; 1 */
    SDL_GPU_BLENDFACTOR_SRC_COLOR,                 /**&lt; source color */
    SDL_GPU_BLENDFACTOR_ONE_MINUS_SRC_COLOR,       /**&lt; 1 - source color */
    SDL_GPU_BLENDFACTOR_DST_COLOR,                 /**&lt; destination color */
    SDL_GPU_BLENDFACTOR_ONE_MINUS_DST_COLOR,       /**&lt; 1 - destination color */
    SDL_GPU_BLENDFACTOR_SRC_ALPHA,                 /**&lt; source alpha */
    SDL_GPU_BLENDFACTOR_ONE_MINUS_SRC_ALPHA,       /**&lt; 1 - source alpha */
    SDL_GPU_BLENDFACTOR_DST_ALPHA,                 /**&lt; destination alpha */
    SDL_GPU_BLENDFACTOR_ONE_MINUS_DST_ALPHA,       /**&lt; 1 - destination alpha */
    SDL_GPU_BLENDFACTOR_CONSTANT_COLOR,            /**&lt; blend constant */
    SDL_GPU_BLENDFACTOR_ONE_MINUS_CONSTANT_COLOR,  /**&lt; 1 - blend constant */
    SDL_GPU_BLENDFACTOR_SRC_ALPHA_SATURATE         /**&lt; min(source alpha, 1 - destination alpha) */
} SDL_GPUBlendFactor;</code></pre><h2>DESCRIPTION</h2>
<p>The source color is the value written by the fragment shader. The destination color is the value currently existing in the texture.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUGraphicsPipeline</b>(3)</p>
