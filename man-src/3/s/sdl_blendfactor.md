---
title: "SDL_BlendFactor(3)"
name: "sdl_blendfactor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_blendfactor/"
description: "SDL_BlendFactor – The normalized factor used to multiply pixel components."
---

<p>SDL_BlendFactor – The normalized factor used to multiply pixel components.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_blendmode.h&gt;
typedef enum SDL_BlendFactor
{
    SDL_BLENDFACTOR_ZERO                = 0x1,  /**&lt; 0, 0, 0, 0 */
    SDL_BLENDFACTOR_ONE                 = 0x2,  /**&lt; 1, 1, 1, 1 */
    SDL_BLENDFACTOR_SRC_COLOR           = 0x3,  /**&lt; srcR, srcG, srcB, srcA */
    SDL_BLENDFACTOR_ONE_MINUS_SRC_COLOR = 0x4,  /**&lt; 1-srcR, 1-srcG, 1-srcB, 1-srcA */
    SDL_BLENDFACTOR_SRC_ALPHA           = 0x5,  /**&lt; srcA, srcA, srcA, srcA */
    SDL_BLENDFACTOR_ONE_MINUS_SRC_ALPHA = 0x6,  /**&lt; 1-srcA, 1-srcA, 1-srcA, 1-srcA */
    SDL_BLENDFACTOR_DST_COLOR           = 0x7,  /**&lt; dstR, dstG, dstB, dstA */
    SDL_BLENDFACTOR_ONE_MINUS_DST_COLOR = 0x8,  /**&lt; 1-dstR, 1-dstG, 1-dstB, 1-dstA */
    SDL_BLENDFACTOR_DST_ALPHA           = 0x9,  /**&lt; dstA, dstA, dstA, dstA */
    SDL_BLENDFACTOR_ONE_MINUS_DST_ALPHA = 0xA   /**&lt; 1-dstA, 1-dstA, 1-dstA, 1-dstA */
} SDL_BlendFactor;</code></pre><h2>DESCRIPTION</h2>
<p>The blend factors are multiplied with the pixels from a drawing operation (src) and the pixels from the render target (dst) before the blend operation. The comma-separated factors listed above are always applied in the component order red, green, blue, and alpha.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
