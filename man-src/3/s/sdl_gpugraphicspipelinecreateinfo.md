---
title: "SDL_GPUGraphicsPipelineCreateInfo(3)"
name: "sdl_gpugraphicspipelinecreateinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpugraphicspipelinecreateinfo/"
description: "SDL_GPUGraphicsPipelineCreateInfo – A structure specifying the parameters of a graphics pipeline state."
---

<p>SDL_GPUGraphicsPipelineCreateInfo – A structure specifying the parameters of a graphics pipeline state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUGraphicsPipelineCreateInfo
{
    SDL_GPUShader *vertex_shader;                   /**&lt; The vertex shader used by the graphics pipeline. */
    SDL_GPUShader *fragment_shader;                 /**&lt; The fragment shader used by the graphics pipeline. */
    SDL_GPUVertexInputState vertex_input_state;     /**&lt; The vertex layout of the graphics pipeline. */
    SDL_GPUPrimitiveType primitive_type;            /**&lt; The primitive topology of the graphics pipeline. */
    SDL_GPURasterizerState rasterizer_state;        /**&lt; The rasterizer state of the graphics pipeline. */
    SDL_GPUMultisampleState multisample_state;      /**&lt; The multisample state of the graphics pipeline. */
    SDL_GPUDepthStencilState depth_stencil_state;   /**&lt; The depth-stencil state of the graphics pipeline. */
    SDL_GPUGraphicsPipelineTargetInfo target_info;  /**&lt; Formats and blend modes for the render targets of the graphics pipeline. */
    SDL_PropertiesID props;                         /**&lt; A properties ID for extensions. Should be 0 if no extensions are needed. */
} SDL_GPUGraphicsPipelineCreateInfo;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUGraphicsPipeline</b>(3), <b>SDL_GPUShader</b>(3type), <b>SDL_GPUVertexInputState</b>(3type), <b>SDL_GPUPrimitiveType</b>(3type), <b>SDL_GPURasterizerState</b>(3type), <b>SDL_GPUMultisampleState</b>(3type), <b>SDL_GPUDepthStencilState</b>(3type), <b>SDL_GPUGraphicsPipelineTargetInfo</b>(3type)</p>
