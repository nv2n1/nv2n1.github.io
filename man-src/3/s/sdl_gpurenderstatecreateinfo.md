---
title: "SDL_GPURenderStateCreateInfo(3)"
name: "sdl_gpurenderstatecreateinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpurenderstatecreateinfo/"
description: "SDL_GPURenderStateCreateInfo – A structure specifying the parameters of a GPU render state."
---

<p>SDL_GPURenderStateCreateInfo – A structure specifying the parameters of a GPU render state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
typedef struct SDL_GPURenderStateCreateInfo
{
    SDL_GPUShader *fragment_shader; /**&lt; The fragment shader to use when this render state is active */
    Sint32 num_sampler_bindings;    /**&lt; The number of additional fragment samplers to bind when this render state is active */
    const SDL_GPUTextureSamplerBinding *sampler_bindings;   /**&lt; Additional fragment samplers to bind when this render state is active */
    Sint32 num_storage_textures;    /**&lt; The number of storage textures to bind when this render state is active */
    SDL_GPUTexture *const *storage_textures;    /**&lt; Storage textures to bind when this render state is active */
    Sint32 num_storage_buffers;     /**&lt; The number of storage buffers to bind when this render state is active */
    SDL_GPUBuffer *const *storage_buffers;      /**&lt; Storage buffers to bind when this render state is active */
    SDL_PropertiesID props;         /**&lt; A properties ID for extensions. Should be 0 if no extensions are needed. */
} SDL_GPURenderStateCreateInfo;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPURenderState</b>(3)</p>
