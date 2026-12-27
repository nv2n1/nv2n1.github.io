---
title: "SDL_GPUBufferBinding(3)"
name: "sdl_gpubufferbinding"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpubufferbinding/"
description: "SDL_GPUBufferBinding – A structure specifying parameters in a buffer binding call."
---

<p>SDL_GPUBufferBinding – A structure specifying parameters in a buffer binding call.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUBufferBinding
{
    SDL_GPUBuffer *buffer;  /**&lt; The buffer to bind. Must have been created with SDL_GPU_BUFFERUSAGE_VERTEX for SDL_BindGPUVertexBuffers, or SDL_GPU_BUFFERUSAGE_INDEX for SDL_BindGPUIndexBuffer. */
    Uint32 offset;          /**&lt; The starting byte of the data to bind in the buffer. */
} SDL_GPUBufferBinding;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BindGPUVertexBuffers</b>(3), <b>SDL_BindGPUIndexBuffer</b>(3)</p>
