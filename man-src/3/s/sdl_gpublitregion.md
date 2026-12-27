---
title: "SDL_GPUBlitRegion(3)"
name: "sdl_gpublitregion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpublitregion/"
description: "SDL_GPUBlitRegion – A structure specifying a region of a texture used in the blit operation."
---

<p>SDL_GPUBlitRegion – A structure specifying a region of a texture used in the blit operation.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUBlitRegion
{
    SDL_GPUTexture *texture;      /**&lt; The texture. */
    Uint32 mip_level;             /**&lt; The mip level index of the region. */
    Uint32 layer_or_depth_plane;  /**&lt; The layer index or depth plane of the region. This value is treated as a layer index on 2D array and cube textures, and as a depth plane on 3D textures. */
    Uint32 x;                     /**&lt; The left offset of the region. */
    Uint32 y;                     /**&lt; The top offset of the region.  */
    Uint32 w;                     /**&lt; The width of the region. */
    Uint32 h;                     /**&lt; The height of the region. */
} SDL_GPUBlitRegion;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BlitGPUTexture</b>(3)</p>
