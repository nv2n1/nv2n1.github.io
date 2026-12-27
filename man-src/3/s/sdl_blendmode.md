---
title: "SDL_BlendMode(3)"
name: "sdl_blendmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_blendmode/"
description: "SDL_BlendMode – A set of blend modes used in drawing operations."
---

<p>SDL_BlendMode – A set of blend modes used in drawing operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_blendmode.h&gt;
typedef Uint32 SDL_BlendMode;
#define SDL_BLENDMODE_NONE                  0x00000000u /**&lt; no blending: dstRGBA = srcRGBA */
#define SDL_BLENDMODE_BLEND                 0x00000001u /**&lt; alpha blending: dstRGB = (srcRGB * srcA) + (dstRGB * (1-srcA)), dstA = srcA + (dstA * (1-srcA)) */
#define SDL_BLENDMODE_BLEND_PREMULTIPLIED   0x00000010u /**&lt; pre-multiplied alpha blending: dstRGBA = srcRGBA + (dstRGBA * (1-srcA)) */
#define SDL_BLENDMODE_ADD                   0x00000002u /**&lt; additive blending: dstRGB = (srcRGB * srcA) + dstRGB, dstA = dstA */
#define SDL_BLENDMODE_ADD_PREMULTIPLIED     0x00000020u /**&lt; pre-multiplied additive blending: dstRGB = srcRGB + dstRGB, dstA = dstA */
#define SDL_BLENDMODE_MOD                   0x00000004u /**&lt; color modulate: dstRGB = srcRGB * dstRGB, dstA = dstA */
#define SDL_BLENDMODE_MUL                   0x00000008u /**&lt; color multiply: dstRGB = (srcRGB * dstRGB) + (dstRGB * (1-srcA)), dstA = dstA */
#define SDL_BLENDMODE_INVALID               0x7FFFFFFFu</code></pre><h2>DESCRIPTION</h2>
<p>These predefined blend modes are supported everywhere.</p>
<p>Additional values may be obtained from <b>SDL_ComposeCustomBlendMode</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ComposeCustomBlendMode</b>(3)</p>
