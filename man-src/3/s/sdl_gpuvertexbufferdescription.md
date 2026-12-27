---
title: "SDL_GPUVertexBufferDescription(3)"
name: "sdl_gpuvertexbufferdescription"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpuvertexbufferdescription/"
description: "SDL_GPUVertexBufferDescription – A structure specifying the parameters of vertex buffers used in a graphics pipeline."
---

<p>SDL_GPUVertexBufferDescription – A structure specifying the parameters of vertex buffers used in a graphics pipeline.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUVertexBufferDescription
{
    Uint32 slot;                        /**&lt; The binding slot of the vertex buffer. */
    Uint32 pitch;                       /**&lt; The size of a single element + the offset between elements. */
    SDL_GPUVertexInputRate input_rate;  /**&lt; Whether attribute addressing is a function of the vertex index or instance index. */
    Uint32 instance_step_rate;          /**&lt; Reserved for future use. Must be set to 0. */
} SDL_GPUVertexBufferDescription;</code></pre><h2>DESCRIPTION</h2>
<p>When you call <b>SDL_BindGPUVertexBuffers</b>, you specify the binding slots of the vertex buffers. For example if you called <b>SDL_BindGPUVertexBuffers</b> with a first_slot of 2 and num_bindings of 3, the binding slots 2, 3, 4 would be used by the vertex buffers you pass in.</p>
<p>Vertex attributes are linked to buffers via the buffer_slot field of <b>SDL_GPUVertexAttribute</b>. For example, if an attribute has a buffer_slot of 0, then that attribute belongs to the vertex buffer bound at slot 0.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GPUVertexAttribute</b>(3type), <b>SDL_GPUVertexInputRate</b>(3type)</p>
