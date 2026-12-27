---
title: "SDL_GPUShaderFormat(3)"
name: "sdl_gpushaderformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpushaderformat/"
description: "SDL_GPUShaderFormat – Specifies the format of shader code."
---

<p>SDL_GPUShaderFormat – Specifies the format of shader code.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef Uint32 SDL_GPUShaderFormat;
#define SDL_GPU_SHADERFORMAT_INVALID  0
#define SDL_GPU_SHADERFORMAT_PRIVATE  (1u &lt;&lt; 0) /**&lt; Shaders for NDA'd platforms. */
#define SDL_GPU_SHADERFORMAT_SPIRV    (1u &lt;&lt; 1) /**&lt; SPIR-V shaders for Vulkan. */
#define SDL_GPU_SHADERFORMAT_DXBC     (1u &lt;&lt; 2) /**&lt; DXBC SM5_1 shaders for D3D12. */
#define SDL_GPU_SHADERFORMAT_DXIL     (1u &lt;&lt; 3) /**&lt; DXIL SM6_0 shaders for D3D12. */
#define SDL_GPU_SHADERFORMAT_MSL      (1u &lt;&lt; 4) /**&lt; MSL shaders for Metal. */
#define SDL_GPU_SHADERFORMAT_METALLIB (1u &lt;&lt; 5) /**&lt; Precompiled metallib shaders for Metal. */</code></pre><h2>DESCRIPTION</h2>
<p>Each format corresponds to a specific backend that accepts it.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUShader</b>(3)</p>
