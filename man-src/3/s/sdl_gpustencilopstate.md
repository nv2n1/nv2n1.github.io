---
title: "SDL_GPUStencilOpState(3)"
name: "sdl_gpustencilopstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpustencilopstate/"
description: "SDL_GPUStencilOpState – A structure specifying the stencil operation state of a graphics pipeline."
---

<p>SDL_GPUStencilOpState – A structure specifying the stencil operation state of a graphics pipeline.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUStencilOpState
{
    SDL_GPUStencilOp fail_op;        /**&lt; The action performed on samples that fail the stencil test. */
    SDL_GPUStencilOp pass_op;        /**&lt; The action performed on samples that pass the depth and stencil tests. */
    SDL_GPUStencilOp depth_fail_op;  /**&lt; The action performed on samples that pass the stencil test and fail the depth test. */
    SDL_GPUCompareOp compare_op;     /**&lt; The comparison operator used in the stencil test. */
} SDL_GPUStencilOpState;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GPUDepthStencilState</b>(3type)</p>
