---
title: "SDL_GPUComputePipelineCreateInfo(3)"
name: "sdl_gpucomputepipelinecreateinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpucomputepipelinecreateinfo/"
description: "SDL_GPUComputePipelineCreateInfo – A structure specifying the parameters of a compute pipeline state."
---

<p>SDL_GPUComputePipelineCreateInfo – A structure specifying the parameters of a compute pipeline state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUComputePipelineCreateInfo
{
    size_t code_size;                       /**&lt; The size in bytes of the compute shader code pointed to. */
    const Uint8 *code;                      /**&lt; A pointer to compute shader code. */
    const char *entrypoint;                 /**&lt; A pointer to a null-terminated UTF-8 string specifying the entry point function name for the shader. */
    SDL_GPUShaderFormat format;             /**&lt; The format of the compute shader code. */
    Uint32 num_samplers;                    /**&lt; The number of samplers defined in the shader. */
    Uint32 num_readonly_storage_textures;   /**&lt; The number of readonly storage textures defined in the shader. */
    Uint32 num_readonly_storage_buffers;    /**&lt; The number of readonly storage buffers defined in the shader. */
    Uint32 num_readwrite_storage_textures;  /**&lt; The number of read-write storage textures defined in the shader. */
    Uint32 num_readwrite_storage_buffers;   /**&lt; The number of read-write storage buffers defined in the shader. */
    Uint32 num_uniform_buffers;             /**&lt; The number of uniform buffers defined in the shader. */
    Uint32 threadcount_x;                   /**&lt; The number of threads in the X dimension. This should match the value in the shader. */
    Uint32 threadcount_y;                   /**&lt; The number of threads in the Y dimension. This should match the value in the shader. */
    Uint32 threadcount_z;                   /**&lt; The number of threads in the Z dimension. This should match the value in the shader. */
    SDL_PropertiesID props;                 /**&lt; A properties ID for extensions. Should be 0 if no extensions are needed. */
} SDL_GPUComputePipelineCreateInfo;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUComputePipeline</b>(3), <b>SDL_GPUShaderFormat</b>(3type)</p>
