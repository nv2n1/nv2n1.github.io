---
title: "SDL_GPUStorageTextureReadWriteBinding(3)"
name: "sdl_gpustoragetexturereadwritebinding"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpustoragetexturereadwritebinding/"
description: "SDL_GPUStorageTextureReadWriteBinding – A structure specifying parameters related to binding textures in a compute pass."
---

<p>SDL_GPUStorageTextureReadWriteBinding – A structure specifying parameters related to binding textures in a compute pass.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUStorageTextureReadWriteBinding
{
    SDL_GPUTexture *texture;  /**&lt; The texture to bind. Must have been created with SDL_GPU_TEXTUREUSAGE_COMPUTE_STORAGE_WRITE or SDL_GPU_TEXTUREUSAGE_COMPUTE_STORAGE_SIMULTANEOUS_READ_WRITE. */
    Uint32 mip_level;         /**&lt; The mip level index to bind. */
    Uint32 layer;             /**&lt; The layer index to bind. */
    bool cycle;               /**&lt; true cycles the texture if it is already bound. */
    Uint8 padding1;
    Uint8 padding2;
    Uint8 padding3;
} SDL_GPUStorageTextureReadWriteBinding;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BeginGPUComputePass</b>(3)</p>
