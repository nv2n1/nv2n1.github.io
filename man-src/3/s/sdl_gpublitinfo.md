---
title: "SDL_GPUBlitInfo(3)"
name: "sdl_gpublitinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpublitinfo/"
description: "SDL_GPUBlitInfo – A structure containing parameters for a blit command."
---

<p>SDL_GPUBlitInfo – A structure containing parameters for a blit command.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUBlitInfo {
    SDL_GPUBlitRegion source;       /**&lt; The source region for the blit. */
    SDL_GPUBlitRegion destination;  /**&lt; The destination region for the blit. */
    SDL_GPULoadOp load_op;          /**&lt; What is done with the contents of the destination before the blit. */
    SDL_FColor clear_color;         /**&lt; The color to clear the destination region to before the blit. Ignored if load_op is not SDL_GPU_LOADOP_CLEAR. */
    SDL_FlipMode flip_mode;         /**&lt; The flip mode for the source region. */
    SDL_GPUFilter filter;           /**&lt; The filter mode used when blitting. */
    bool cycle;                     /**&lt; true cycles the destination texture if it is already bound. */
    Uint8 padding1;
    Uint8 padding2;
    Uint8 padding3;
} SDL_GPUBlitInfo;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BlitGPUTexture</b>(3)</p>
