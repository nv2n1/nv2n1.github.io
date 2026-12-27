---
title: "SDL_GPUDepthStencilTargetInfo(3)"
name: "sdl_gpudepthstenciltargetinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpudepthstenciltargetinfo/"
description: "SDL_GPUDepthStencilTargetInfo – A structure specifying the parameters of a depth-stencil target used by a render pass."
---

<p>SDL_GPUDepthStencilTargetInfo – A structure specifying the parameters of a depth-stencil target used by a render pass.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUDepthStencilTargetInfo
{
    SDL_GPUTexture *texture;               /**&lt; The texture that will be used as the depth stencil target by the render pass. */
    float clear_depth;                     /**&lt; The value to clear the depth component to at the beginning of the render pass. Ignored if SDL_GPU_LOADOP_CLEAR is not used. */
    SDL_GPULoadOp load_op;                 /**&lt; What is done with the depth contents at the beginning of the render pass. */
    SDL_GPUStoreOp store_op;               /**&lt; What is done with the depth results of the render pass. */
    SDL_GPULoadOp stencil_load_op;         /**&lt; What is done with the stencil contents at the beginning of the render pass. */
    SDL_GPUStoreOp stencil_store_op;       /**&lt; What is done with the stencil results of the render pass. */
    bool cycle;                            /**&lt; true cycles the texture if the texture is bound and any load ops are not LOAD */
    Uint8 clear_stencil;                   /**&lt; The value to clear the stencil component to at the beginning of the render pass. Ignored if SDL_GPU_LOADOP_CLEAR is not used. */
    Uint8 mip_level;                       /**&lt; The mip level to use as the depth stencil target. */
    Uint8 layer;                           /**&lt; The layer index to use as the depth stencil target. */
} SDL_GPUDepthStencilTargetInfo;</code></pre><h2>DESCRIPTION</h2>
<p>The load_op field determines what is done with the depth contents of the texture at the beginning of the render pass.</p>
<p>• LOAD: Loads the depth values currently in the texture.</p>
<p>• CLEAR: Clears the texture to a single depth.</p>
<p>• DONT_CARE: The driver will do whatever it wants with the memory. This is a good option if you know that every single pixel will be touched in the render pass.</p>
<p>The store_op field determines what is done with the depth results of the render pass.</p>
<p>• STORE: Stores the depth results in the texture.</p>
<p>• DONT_CARE: The driver will do whatever it wants with the depth results. This is often a good option for depth/stencil textures that don't need to be reused again.</p>
<p>The stencil_load_op field determines what is done with the stencil contents of the texture at the beginning of the render pass.</p>
<p>• LOAD: Loads the stencil values currently in the texture.</p>
<p>• CLEAR: Clears the stencil values to a single value.</p>
<p>• DONT_CARE: The driver will do whatever it wants with the memory. This is a good option if you know that every single pixel will be touched in the render pass.</p>
<p>The stencil_store_op field determines what is done with the stencil results of the render pass.</p>
<p>• STORE: Stores the stencil results in the texture.</p>
<p>• DONT_CARE: The driver will do whatever it wants with the stencil results. This is often a good option for depth/stencil textures that don't need to be reused again.</p>
<p>Note that depth/stencil targets do not support multisample resolves.</p>
<p>Due to ABI limitations, depth textures with more than 255 layers are not supported.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BeginGPURenderPass</b>(3)</p>
