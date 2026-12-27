---
title: "SDL_GPUStorageBufferReadWriteBinding(3)"
name: "sdl_gpustoragebufferreadwritebinding"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpustoragebufferreadwritebinding/"
description: "SDL_GPUStorageBufferReadWriteBinding – A structure specifying parameters related to binding buffers in a compute pass."
---

<p>SDL_GPUStorageBufferReadWriteBinding – A structure specifying parameters related to binding buffers in a compute pass.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUStorageBufferReadWriteBinding
{
    SDL_GPUBuffer *buffer;  /**&lt; The buffer to bind. Must have been created with SDL_GPU_BUFFERUSAGE_COMPUTE_STORAGE_WRITE. */
    bool cycle;             /**&lt; true cycles the buffer if it is already bound. */
    Uint8 padding1;
    Uint8 padding2;
    Uint8 padding3;
} SDL_GPUStorageBufferReadWriteBinding;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BeginGPUComputePass</b>(3)</p>
