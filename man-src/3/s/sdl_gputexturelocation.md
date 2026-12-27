---
title: "SDL_GPUTextureLocation(3)"
name: "sdl_gputexturelocation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputexturelocation/"
description: "SDL_GPUTextureLocation – A structure specifying a location in a texture."
---

<p>SDL_GPUTextureLocation – A structure specifying a location in a texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUTextureLocation
{
    SDL_GPUTexture *texture;  /**&lt; The texture used in the copy operation. */
    Uint32 mip_level;         /**&lt; The mip level index of the location. */
    Uint32 layer;             /**&lt; The layer index of the location. */
    Uint32 x;                 /**&lt; The left offset of the location. */
    Uint32 y;                 /**&lt; The top offset of the location. */
    Uint32 z;                 /**&lt; The front offset of the location. */
} SDL_GPUTextureLocation;</code></pre><h2>DESCRIPTION</h2>
<p>Used when copying data from one texture to another.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CopyGPUTextureToTexture</b>(3)</p>
