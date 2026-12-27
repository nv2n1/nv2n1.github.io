---
title: "SDL_GPUVertexAttribute(3)"
name: "sdl_gpuvertexattribute"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpuvertexattribute/"
description: "SDL_GPUVertexAttribute – A structure specifying a vertex attribute."
---

<p>SDL_GPUVertexAttribute – A structure specifying a vertex attribute.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUVertexAttribute
{
    Uint32 location;                    /**&lt; The shader input location index. */
    Uint32 buffer_slot;                 /**&lt; The binding slot of the associated vertex buffer. */
    SDL_GPUVertexElementFormat format;  /**&lt; The size and type of the attribute data. */
    Uint32 offset;                      /**&lt; The byte offset of this attribute relative to the start of the vertex element. */
} SDL_GPUVertexAttribute;</code></pre><h2>DESCRIPTION</h2>
<p>All vertex attribute locations provided to an <b>SDL_GPUVertexInputState</b> must be unique.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GPUVertexBufferDescription</b>(3type), <b>SDL_GPUVertexInputState</b>(3type), <b>SDL_GPUVertexElementFormat</b>(3type)</p>
