---
title: "SDL_GPUShaderStage(3)"
name: "sdl_gpushaderstage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpushaderstage/"
description: "SDL_GPUShaderStage – Specifies which stage a shader program corresponds to."
---

<p>SDL_GPUShaderStage – Specifies which stage a shader program corresponds to.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUShaderStage
{
    SDL_GPU_SHADERSTAGE_VERTEX,
    SDL_GPU_SHADERSTAGE_FRAGMENT
} SDL_GPUShaderStage;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUShader</b>(3)</p>
