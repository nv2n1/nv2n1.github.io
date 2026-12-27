---
title: "SDL_GPUMultisampleState(3)"
name: "sdl_gpumultisamplestate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpumultisamplestate/"
description: "SDL_GPUMultisampleState – A structure specifying the parameters of the graphics pipeline multisample state."
---

<p>SDL_GPUMultisampleState – A structure specifying the parameters of the graphics pipeline multisample state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUMultisampleState
{
    SDL_GPUSampleCount sample_count;  /**&lt; The number of samples to be used in rasterization. */
    Uint32 sample_mask;               /**&lt; Reserved for future use. Must be set to 0. */
    bool enable_mask;                 /**&lt; Reserved for future use. Must be set to false. */
    bool enable_alpha_to_coverage;    /**&lt; true enables the alpha-to-coverage feature. */
    Uint8 padding2;
    Uint8 padding3;
} SDL_GPUMultisampleState;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GPUGraphicsPipelineCreateInfo</b>(3type)</p>
