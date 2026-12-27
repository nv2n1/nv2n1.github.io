---
title: "SDL_GPUColorTargetBlendState(3)"
name: "sdl_gpucolortargetblendstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpucolortargetblendstate/"
description: "SDL_GPUColorTargetBlendState – A structure specifying the blend state of a color target."
---

<p>SDL_GPUColorTargetBlendState – A structure specifying the blend state of a color target.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUColorTargetBlendState
{
    SDL_GPUBlendFactor src_color_blendfactor;     /**&lt; The value to be multiplied by the source RGB value. */
    SDL_GPUBlendFactor dst_color_blendfactor;     /**&lt; The value to be multiplied by the destination RGB value. */
    SDL_GPUBlendOp color_blend_op;                /**&lt; The blend operation for the RGB components. */
    SDL_GPUBlendFactor src_alpha_blendfactor;     /**&lt; The value to be multiplied by the source alpha. */
    SDL_GPUBlendFactor dst_alpha_blendfactor;     /**&lt; The value to be multiplied by the destination alpha. */
    SDL_GPUBlendOp alpha_blend_op;                /**&lt; The blend operation for the alpha component. */
    SDL_GPUColorComponentFlags color_write_mask;  /**&lt; A bitmask specifying which of the RGBA components are enabled for writing. Writes to all channels if enable_color_write_mask is false. */
    bool enable_blend;                            /**&lt; Whether blending is enabled for the color target. */
    bool enable_color_write_mask;                 /**&lt; Whether the color write mask is enabled. */
    Uint8 padding1;
    Uint8 padding2;
} SDL_GPUColorTargetBlendState;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GPUColorTargetDescription</b>(3type), <b>SDL_GPUBlendFactor</b>(3type), <b>SDL_GPUBlendOp</b>(3type), <b>SDL_GPUColorComponentFlags</b>(3type)</p>
