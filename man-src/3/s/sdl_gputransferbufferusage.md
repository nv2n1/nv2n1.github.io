---
title: "SDL_GPUTransferBufferUsage(3)"
name: "sdl_gputransferbufferusage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputransferbufferusage/"
description: "SDL_GPUTransferBufferUsage – Specifies how a transfer buffer is intended to be used by the client."
---

<p>SDL_GPUTransferBufferUsage – Specifies how a transfer buffer is intended to be used by the client.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUTransferBufferUsage
{
    SDL_GPU_TRANSFERBUFFERUSAGE_UPLOAD,
    SDL_GPU_TRANSFERBUFFERUSAGE_DOWNLOAD
} SDL_GPUTransferBufferUsage;</code></pre><h2>DESCRIPTION</h2>
<p>Note that mapping and copying FROM an upload transfer buffer or TO a download transfer buffer is undefined behavior.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUTransferBuffer</b>(3)</p>
