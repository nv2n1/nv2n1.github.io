---
title: "SDL_GPUCubeMapFace(3)"
name: "sdl_gpucubemapface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpucubemapface/"
description: "SDL_GPUCubeMapFace – Specifies the face of a cube map."
---

<p>SDL_GPUCubeMapFace – Specifies the face of a cube map.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUCubeMapFace
{
    SDL_GPU_CUBEMAPFACE_POSITIVEX,
    SDL_GPU_CUBEMAPFACE_NEGATIVEX,
    SDL_GPU_CUBEMAPFACE_POSITIVEY,
    SDL_GPU_CUBEMAPFACE_NEGATIVEY,
    SDL_GPU_CUBEMAPFACE_POSITIVEZ,
    SDL_GPU_CUBEMAPFACE_NEGATIVEZ
} SDL_GPUCubeMapFace;</code></pre><h2>DESCRIPTION</h2>
<p>Can be passed in as the layer field in texture-related structs.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
