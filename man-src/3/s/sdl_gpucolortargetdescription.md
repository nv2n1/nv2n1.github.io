---
title: "SDL_GPUColorTargetDescription(3)"
name: "sdl_gpucolortargetdescription"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpucolortargetdescription/"
description: "SDL_GPUColorTargetDescription – A structure specifying the parameters of color targets used in a graphics pipeline."
---

<p>SDL_GPUColorTargetDescription – A structure specifying the parameters of color targets used in a graphics pipeline.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUColorTargetDescription
{
    SDL_GPUTextureFormat format;               /**&lt; The pixel format of the texture to be used as a color target. */
    SDL_GPUColorTargetBlendState blend_state;  /**&lt; The blend state to be used for the color target. */
} SDL_GPUColorTargetDescription;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GPUGraphicsPipelineTargetInfo</b>(3type)</p>
