---
title: "SDL_GPURasterizerState(3)"
name: "sdl_gpurasterizerstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpurasterizerstate/"
description: "SDL_GPURasterizerState – A structure specifying the parameters of the graphics pipeline rasterizer state."
---

<p>SDL_GPURasterizerState – A structure specifying the parameters of the graphics pipeline rasterizer state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPURasterizerState
{
    SDL_GPUFillMode fill_mode;         /**&lt; Whether polygons will be filled in or drawn as lines. */
    SDL_GPUCullMode cull_mode;         /**&lt; The facing direction in which triangles will be culled. */
    SDL_GPUFrontFace front_face;       /**&lt; The vertex winding that will cause a triangle to be determined as front-facing. */
    float depth_bias_constant_factor;  /**&lt; A scalar factor controlling the depth value added to each fragment. */
    float depth_bias_clamp;            /**&lt; The maximum depth bias of a fragment. */
    float depth_bias_slope_factor;     /**&lt; A scalar factor applied to a fragment's slope in depth calculations. */
    bool enable_depth_bias;            /**&lt; true to bias fragment depth values. */
    bool enable_depth_clip;            /**&lt; true to enable depth clip, false to enable depth clamp. */
    Uint8 padding1;
    Uint8 padding2;
} SDL_GPURasterizerState;</code></pre><h2>DESCRIPTION</h2>
<p>Note that <b>SDL_GPU_FILLMODE_LINE</b> is not supported on many Android devices. For those devices, the fill mode will automatically fall back to FILL.</p>
<p>Also note that the D3D12 driver will enable depth clamping even if enable_depth_clip is true. If you need this clamp+clip behavior, consider enabling depth clip and then manually clamping depth in your fragment shaders on Metal and Vulkan.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GPUGraphicsPipelineCreateInfo</b>(3type)</p>
