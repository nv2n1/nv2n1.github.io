---
title: "SDL_GPUTransferBufferLocation(3)"
name: "sdl_gputransferbufferlocation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputransferbufferlocation/"
description: "SDL_GPUTransferBufferLocation – A structure specifying a location in a transfer buffer."
---

<p>SDL_GPUTransferBufferLocation – A structure specifying a location in a transfer buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUTransferBufferLocation
{
    SDL_GPUTransferBuffer *transfer_buffer;  /**&lt; The transfer buffer used in the transfer operation. */
    Uint32 offset;                           /**&lt; The starting byte of the buffer data in the transfer buffer. */
} SDL_GPUTransferBufferLocation;</code></pre><h2>DESCRIPTION</h2>
<p>Used when transferring buffer data to or from a transfer buffer.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_UploadToGPUBuffer</b>(3), <b>SDL_DownloadFromGPUBuffer</b>(3)</p>
