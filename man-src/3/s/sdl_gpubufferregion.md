---
title: "SDL_GPUBufferRegion(3)"
name: "sdl_gpubufferregion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpubufferregion/"
description: "SDL_GPUBufferRegion – A structure specifying a region of a buffer."
---

<p>SDL_GPUBufferRegion – A structure specifying a region of a buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUBufferRegion
{
    SDL_GPUBuffer *buffer;  /**&lt; The buffer. */
    Uint32 offset;          /**&lt; The starting byte within the buffer. */
    Uint32 size;            /**&lt; The size in bytes of the region. */
} SDL_GPUBufferRegion;</code></pre><h2>DESCRIPTION</h2>
<p>Used when transferring data to or from buffers.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_UploadToGPUBuffer</b>(3), <b>SDL_DownloadFromGPUBuffer</b>(3)</p>
