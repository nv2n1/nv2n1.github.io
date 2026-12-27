---
title: "SDL_GPUTransferBufferCreateInfo(3)"
name: "sdl_gputransferbuffercreateinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputransferbuffercreateinfo/"
description: "SDL_GPUTransferBufferCreateInfo – A structure specifying the parameters of a transfer buffer."
---

<p>SDL_GPUTransferBufferCreateInfo – A structure specifying the parameters of a transfer buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUTransferBufferCreateInfo
{
    SDL_GPUTransferBufferUsage usage;  /**&lt; How the transfer buffer is intended to be used by the client. */
    Uint32 size;                       /**&lt; The size in bytes of the transfer buffer. */
    SDL_PropertiesID props;            /**&lt; A properties ID for extensions. Should be 0 if no extensions are needed. */
} SDL_GPUTransferBufferCreateInfo;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUTransferBuffer</b>(3)</p>
