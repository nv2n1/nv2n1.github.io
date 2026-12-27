---
title: "SDL_GPUDepthStencilState(3)"
name: "sdl_gpudepthstencilstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpudepthstencilstate/"
description: "SDL_GPUDepthStencilState – A structure specifying the parameters of the graphics pipeline depth stencil state."
---

<p>SDL_GPUDepthStencilState – A structure specifying the parameters of the graphics pipeline depth stencil state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUDepthStencilState
{
    SDL_GPUCompareOp compare_op;                /**&lt; The comparison operator used for depth testing. */
    SDL_GPUStencilOpState back_stencil_state;   /**&lt; The stencil op state for back-facing triangles. */
    SDL_GPUStencilOpState front_stencil_state;  /**&lt; The stencil op state for front-facing triangles. */
    Uint8 compare_mask;                         /**&lt; Selects the bits of the stencil values participating in the stencil test. */
    Uint8 write_mask;                           /**&lt; Selects the bits of the stencil values updated by the stencil test. */
    bool enable_depth_test;                     /**&lt; true enables the depth test. */
    bool enable_depth_write;                    /**&lt; true enables depth writes. Depth writes are always disabled when enable_depth_test is false. */
    bool enable_stencil_test;                   /**&lt; true enables the stencil test. */
    Uint8 padding1;
    Uint8 padding2;
    Uint8 padding3;
} SDL_GPUDepthStencilState;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GPUGraphicsPipelineCreateInfo</b>(3type)</p>
