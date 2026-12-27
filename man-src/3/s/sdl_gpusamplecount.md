---
title: "SDL_GPUSampleCount(3)"
name: "sdl_gpusamplecount"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpusamplecount/"
description: "SDL_GPUSampleCount – Specifies the sample count of a texture."
---

<p>SDL_GPUSampleCount – Specifies the sample count of a texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUSampleCount
{
    SDL_GPU_SAMPLECOUNT_1,  /**&lt; No multisampling. */
    SDL_GPU_SAMPLECOUNT_2,  /**&lt; MSAA 2x */
    SDL_GPU_SAMPLECOUNT_4,  /**&lt; MSAA 4x */
    SDL_GPU_SAMPLECOUNT_8   /**&lt; MSAA 8x */
} SDL_GPUSampleCount;</code></pre><h2>DESCRIPTION</h2>
<p>Used in multisampling. Note that this value only applies when the texture is used as a render target.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUTexture</b>(3), <b>SDL_GPUTextureSupportsSampleCount</b>(3)</p>
