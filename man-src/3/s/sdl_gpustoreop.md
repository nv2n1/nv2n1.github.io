---
title: "SDL_GPUStoreOp(3)"
name: "sdl_gpustoreop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpustoreop/"
description: "SDL_GPUStoreOp – Specifies how the contents of a texture attached to a render pass are treated at the end of the render pass."
---

<p>SDL_GPUStoreOp – Specifies how the contents of a texture attached to a render pass are treated at the end of the render pass.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUStoreOp
{
    SDL_GPU_STOREOP_STORE,             /**&lt; The contents generated during the render pass will be written to memory. */
    SDL_GPU_STOREOP_DONT_CARE,         /**&lt; The contents generated during the render pass are not needed and may be discarded. The contents will be undefined. */
    SDL_GPU_STOREOP_RESOLVE,           /**&lt; The multisample contents generated during the render pass will be resolved to a non-multisample texture. The contents in the multisample texture may then be discarded and will be undefined. */
    SDL_GPU_STOREOP_RESOLVE_AND_STORE  /**&lt; The multisample contents generated during the render pass will be resolved to a non-multisample texture. The contents in the multisample texture will be written to memory. */
} SDL_GPUStoreOp;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BeginGPURenderPass</b>(3)</p>
