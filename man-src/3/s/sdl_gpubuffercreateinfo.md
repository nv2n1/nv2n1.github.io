---
title: "SDL_GPUBufferCreateInfo(3)"
name: "sdl_gpubuffercreateinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpubuffercreateinfo/"
description: "SDL_GPUBufferCreateInfo – A structure specifying the parameters of a buffer."
---

<p>SDL_GPUBufferCreateInfo – A structure specifying the parameters of a buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUBufferCreateInfo
{
    SDL_GPUBufferUsageFlags usage;  /**&lt; How the buffer is intended to be used by the client. */
    Uint32 size;                    /**&lt; The size in bytes of the buffer. */
    SDL_PropertiesID props;         /**&lt; A properties ID for extensions. Should be 0 if no extensions are needed. */
} SDL_GPUBufferCreateInfo;</code></pre><h2>DESCRIPTION</h2>
<p>Usage flags can be bitwise OR'd together for combinations of usages. Note that certain combinations are invalid, for example VERTEX and INDEX.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUBuffer</b>(3), <b>SDL_GPUBufferUsageFlags</b>(3type)</p>
