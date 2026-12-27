---
title: "SDL_BlendOperation(3)"
name: "sdl_blendoperation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_blendoperation/"
description: "SDL_BlendOperation – The blend operation used when combining source and destination pixel components."
---

<p>SDL_BlendOperation – The blend operation used when combining source and destination pixel components.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_blendmode.h&gt;
typedef enum SDL_BlendOperation
{
    SDL_BLENDOPERATION_ADD              = 0x1,  /**&lt; dst + src: supported by all renderers */
    SDL_BLENDOPERATION_SUBTRACT         = 0x2,  /**&lt; src - dst : supported by D3D, OpenGL, OpenGLES, and Vulkan */
    SDL_BLENDOPERATION_REV_SUBTRACT     = 0x3,  /**&lt; dst - src : supported by D3D, OpenGL, OpenGLES, and Vulkan */
    SDL_BLENDOPERATION_MINIMUM          = 0x4,  /**&lt; min(dst, src) : supported by D3D, OpenGL, OpenGLES, and Vulkan */
    SDL_BLENDOPERATION_MAXIMUM          = 0x5   /**&lt; max(dst, src) : supported by D3D, OpenGL, OpenGLES, and Vulkan */
} SDL_BlendOperation;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
