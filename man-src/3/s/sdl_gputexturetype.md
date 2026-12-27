---
title: "SDL_GPUTextureType(3)"
name: "sdl_gputexturetype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputexturetype/"
description: "SDL_GPUTextureType – Specifies the type of a texture."
---

<p>SDL_GPUTextureType – Specifies the type of a texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUTextureType
{
    SDL_GPU_TEXTURETYPE_2D,         /**&lt; The texture is a 2-dimensional image. */
    SDL_GPU_TEXTURETYPE_2D_ARRAY,   /**&lt; The texture is a 2-dimensional array image. */
    SDL_GPU_TEXTURETYPE_3D,         /**&lt; The texture is a 3-dimensional image. */
    SDL_GPU_TEXTURETYPE_CUBE,       /**&lt; The texture is a cube image. */
    SDL_GPU_TEXTURETYPE_CUBE_ARRAY  /**&lt; The texture is a cube array image. */
} SDL_GPUTextureType;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUTexture</b>(3)</p>
