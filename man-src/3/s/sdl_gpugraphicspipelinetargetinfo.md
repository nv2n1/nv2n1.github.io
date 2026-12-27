---
title: "SDL_GPUGraphicsPipelineTargetInfo(3)"
name: "sdl_gpugraphicspipelinetargetinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpugraphicspipelinetargetinfo/"
description: "SDL_GPUGraphicsPipelineTargetInfo – A structure specifying the descriptions of render targets used in a graphics pipeline."
---

<p>SDL_GPUGraphicsPipelineTargetInfo – A structure specifying the descriptions of render targets used in a graphics pipeline.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUGraphicsPipelineTargetInfo
{
    const SDL_GPUColorTargetDescription *color_target_descriptions;  /**&lt; A pointer to an array of color target descriptions. */
    Uint32 num_color_targets;                                        /**&lt; The number of color target descriptions in the above array. */
    SDL_GPUTextureFormat depth_stencil_format;                       /**&lt; The pixel format of the depth-stencil target. Ignored if has_depth_stencil_target is false. */
    bool has_depth_stencil_target;                                   /**&lt; true specifies that the pipeline uses a depth-stencil target. */
    Uint8 padding1;
    Uint8 padding2;
    Uint8 padding3;
} SDL_GPUGraphicsPipelineTargetInfo;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GPUGraphicsPipelineCreateInfo</b>(3type), <b>SDL_GPUColorTargetDescription</b>(3type), <b>SDL_GPUTextureFormat</b>(3type)</p>
