---
title: "SDL_GPUSamplerMipmapMode(3)"
name: "sdl_gpusamplermipmapmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpusamplermipmapmode/"
description: "SDL_GPUSamplerMipmapMode – Specifies a mipmap mode used by a sampler."
---

<p>SDL_GPUSamplerMipmapMode – Specifies a mipmap mode used by a sampler.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUSamplerMipmapMode
{
    SDL_GPU_SAMPLERMIPMAPMODE_NEAREST,  /**&lt; Point filtering. */
    SDL_GPU_SAMPLERMIPMAPMODE_LINEAR    /**&lt; Linear filtering. */
} SDL_GPUSamplerMipmapMode;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUSampler</b>(3)</p>
