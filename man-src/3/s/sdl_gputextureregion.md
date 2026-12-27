---
title: "SDL_GPUTextureRegion(3)"
name: "sdl_gputextureregion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputextureregion/"
description: "SDL_GPUTextureRegion – A structure specifying a region of a texture."
---

<p>SDL_GPUTextureRegion – A structure specifying a region of a texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUTextureRegion
{
    SDL_GPUTexture *texture;  /**&lt; The texture used in the copy operation. */
    Uint32 mip_level;         /**&lt; The mip level index to transfer. */
    Uint32 layer;             /**&lt; The layer index to transfer. */
    Uint32 x;                 /**&lt; The left offset of the region. */
    Uint32 y;                 /**&lt; The top offset of the region. */
    Uint32 z;                 /**&lt; The front offset of the region. */
    Uint32 w;                 /**&lt; The width of the region. */
    Uint32 h;                 /**&lt; The height of the region. */
    Uint32 d;                 /**&lt; The depth of the region. */
} SDL_GPUTextureRegion;</code></pre><h2>DESCRIPTION</h2>
<p>Used when transferring data to or from a texture.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_UploadToGPUTexture</b>(3), <b>SDL_DownloadFromGPUTexture</b>(3), <b>SDL_CreateGPUTexture</b>(3)</p>
