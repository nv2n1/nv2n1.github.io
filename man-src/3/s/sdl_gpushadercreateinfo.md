---
title: "SDL_GPUShaderCreateInfo(3)"
name: "sdl_gpushadercreateinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpushadercreateinfo/"
description: "SDL_GPUShaderCreateInfo – A structure specifying code and metadata for creating a shader object."
---

<p>SDL_GPUShaderCreateInfo – A structure specifying code and metadata for creating a shader object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUShaderCreateInfo
{
    size_t code_size;             /**&lt; The size in bytes of the code pointed to. */
    const Uint8 *code;            /**&lt; A pointer to shader code. */
    const char *entrypoint;       /**&lt; A pointer to a null-terminated UTF-8 string specifying the entry point function name for the shader. */
    SDL_GPUShaderFormat format;   /**&lt; The format of the shader code. */
    SDL_GPUShaderStage stage;     /**&lt; The stage the shader program corresponds to. */
    Uint32 num_samplers;          /**&lt; The number of samplers defined in the shader. */
    Uint32 num_storage_textures;  /**&lt; The number of storage textures defined in the shader. */
    Uint32 num_storage_buffers;   /**&lt; The number of storage buffers defined in the shader. */
    Uint32 num_uniform_buffers;   /**&lt; The number of uniform buffers defined in the shader. */
    SDL_PropertiesID props;       /**&lt; A properties ID for extensions. Should be 0 if no extensions are needed. */
} SDL_GPUShaderCreateInfo;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUShader</b>(3), <b>SDL_GPUShaderFormat</b>(3type), <b>SDL_GPUShaderStage</b>(3type)</p>
