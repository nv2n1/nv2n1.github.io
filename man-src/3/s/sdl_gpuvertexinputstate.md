---
title: "SDL_GPUVertexInputState(3)"
name: "sdl_gpuvertexinputstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpuvertexinputstate/"
description: "SDL_GPUVertexInputState – A structure specifying the parameters of a graphics pipeline vertex input state."
---

<p>SDL_GPUVertexInputState – A structure specifying the parameters of a graphics pipeline vertex input state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUVertexInputState
{
    const SDL_GPUVertexBufferDescription *vertex_buffer_descriptions; /**&lt; A pointer to an array of vertex buffer descriptions. */
    Uint32 num_vertex_buffers;                                        /**&lt; The number of vertex buffer descriptions in the above array. */
    const SDL_GPUVertexAttribute *vertex_attributes;                  /**&lt; A pointer to an array of vertex attribute descriptions. */
    Uint32 num_vertex_attributes;                                     /**&lt; The number of vertex attribute descriptions in the above array. */
} SDL_GPUVertexInputState;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GPUGraphicsPipelineCreateInfo</b>(3type), <b>SDL_GPUVertexBufferDescription</b>(3type), <b>SDL_GPUVertexAttribute</b>(3type)</p>
