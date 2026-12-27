---
title: "SDL_GPUTextureCreateInfo(3)"
name: "sdl_gputexturecreateinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputexturecreateinfo/"
description: "SDL_GPUTextureCreateInfo – A structure specifying the parameters of a texture."
---

<p>SDL_GPUTextureCreateInfo – A structure specifying the parameters of a texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUTextureCreateInfo
{
    SDL_GPUTextureType type;          /**&lt; The base dimensionality of the texture. */
    SDL_GPUTextureFormat format;      /**&lt; The pixel format of the texture. */
    SDL_GPUTextureUsageFlags usage;   /**&lt; How the texture is intended to be used by the client. */
    Uint32 width;                     /**&lt; The width of the texture. */
    Uint32 height;                    /**&lt; The height of the texture. */
    Uint32 layer_count_or_depth;      /**&lt; The layer count or depth of the texture. This value is treated as a layer count on 2D array textures, and as a depth value on 3D textures. */
    Uint32 num_levels;                /**&lt; The number of mip levels in the texture. */
    SDL_GPUSampleCount sample_count;  /**&lt; The number of samples per texel. Only applies if the texture is used as a render target. */
    SDL_PropertiesID props;           /**&lt; A properties ID for extensions. Should be 0 if no extensions are needed. */
} SDL_GPUTextureCreateInfo;</code></pre><h2>DESCRIPTION</h2>
<p>Usage flags can be bitwise OR'd together for combinations of usages. Note that certain usage combinations are invalid, for example SAMPLER and GRAPHICS_STORAGE.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUTexture</b>(3), <b>SDL_GPUTextureType</b>(3type), <b>SDL_GPUTextureFormat</b>(3type), <b>SDL_GPUTextureUsageFlags</b>(3type), <b>SDL_GPUSampleCount</b>(3type)</p>
