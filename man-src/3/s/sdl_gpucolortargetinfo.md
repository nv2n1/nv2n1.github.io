---
title: "SDL_GPUColorTargetInfo(3)"
name: "sdl_gpucolortargetinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpucolortargetinfo/"
description: "SDL_GPUColorTargetInfo – A structure specifying the parameters of a color target used by a render pass."
---

<p>SDL_GPUColorTargetInfo – A structure specifying the parameters of a color target used by a render pass.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUColorTargetInfo
{
    SDL_GPUTexture *texture;         /**&lt; The texture that will be used as a color target by a render pass. */
    Uint32 mip_level;                /**&lt; The mip level to use as a color target. */
    Uint32 layer_or_depth_plane;     /**&lt; The layer index or depth plane to use as a color target. This value is treated as a layer index on 2D array and cube textures, and as a depth plane on 3D textures. */
    SDL_FColor clear_color;          /**&lt; The color to clear the color target to at the start of the render pass. Ignored if SDL_GPU_LOADOP_CLEAR is not used. */
    SDL_GPULoadOp load_op;           /**&lt; What is done with the contents of the color target at the beginning of the render pass. */
    SDL_GPUStoreOp store_op;         /**&lt; What is done with the results of the render pass. */
    SDL_GPUTexture *resolve_texture; /**&lt; The texture that will receive the results of a multisample resolve operation. Ignored if a RESOLVE* store_op is not used. */
    Uint32 resolve_mip_level;        /**&lt; The mip level of the resolve texture to use for the resolve operation. Ignored if a RESOLVE* store_op is not used. */
    Uint32 resolve_layer;            /**&lt; The layer index of the resolve texture to use for the resolve operation. Ignored if a RESOLVE* store_op is not used. */
    bool cycle;                      /**&lt; true cycles the texture if the texture is bound and load_op is not LOAD */
    bool cycle_resolve_texture;      /**&lt; true cycles the resolve texture if the resolve texture is bound. Ignored if a RESOLVE* store_op is not used. */
    Uint8 padding1;
    Uint8 padding2;
} SDL_GPUColorTargetInfo;</code></pre><h2>DESCRIPTION</h2>
<p>The load_op field determines what is done with the texture at the beginning of the render pass.</p>
<p>• LOAD: Loads the data currently in the texture. Not recommended for multisample textures as it requires significant memory bandwidth.</p>
<p>• CLEAR: Clears the texture to a single color.</p>
<p>• DONT_CARE: The driver will do whatever it wants with the texture memory. This is a good option if you know that every single pixel will be touched in the render pass.</p>
<p>The store_op field determines what is done with the color results of the render pass.</p>
<p>• STORE: Stores the results of the render pass in the texture. Not recommended for multisample textures as it requires significant memory bandwidth.</p>
<p>• DONT_CARE: The driver will do whatever it wants with the texture memory. This is often a good option for depth/stencil textures.</p>
<p>• RESOLVE: Resolves a multisample texture into resolve_texture, which must have a sample count of 1. Then the driver may discard the multisample texture memory. This is the most performant method of resolving a multisample target.</p>
<p>• RESOLVE_AND_STORE: Resolves a multisample texture into the resolve_texture, which must have a sample count of 1. Then the driver stores the multisample texture's contents. Not recommended as it requires significant memory bandwidth.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BeginGPURenderPass</b>(3), <b>SDL_FColor</b>(3type)</p>
