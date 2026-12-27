---
title: "SDL_GPUBufferLocation(3)"
name: "sdl_gpubufferlocation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpubufferlocation/"
description: "SDL_GPUBufferLocation – A structure specifying a location in a buffer."
---

<p>SDL_GPUBufferLocation – A structure specifying a location in a buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUBufferLocation
{
    SDL_GPUBuffer *buffer;  /**&lt; The buffer. */
    Uint32 offset;          /**&lt; The starting byte within the buffer. */
} SDL_GPUBufferLocation;</code></pre><h2>DESCRIPTION</h2>
<p>Used when copying data between buffers.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CopyGPUBufferToBuffer</b>(3)</p>
