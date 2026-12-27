---
title: "SDL_GPUTextureSamplerBinding(3)"
name: "sdl_gputexturesamplerbinding"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputexturesamplerbinding/"
description: "SDL_GPUTextureSamplerBinding – A structure specifying parameters in a sampler binding call."
---

<p>SDL_GPUTextureSamplerBinding – A structure specifying parameters in a sampler binding call.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUTextureSamplerBinding
{
    SDL_GPUTexture *texture;  /**&lt; The texture to bind. Must have been created with SDL_GPU_TEXTUREUSAGE_SAMPLER. */
    SDL_GPUSampler *sampler;  /**&lt; The sampler to bind. */
} SDL_GPUTextureSamplerBinding;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BindGPUVertexSamplers</b>(3), <b>SDL_BindGPUFragmentSamplers</b>(3), <b>SDL_GPUTexture</b>(3type), <b>SDL_GPUSampler</b>(3type)</p>
