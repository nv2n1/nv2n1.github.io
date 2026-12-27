---
title: "SDL_CalculateGPUTextureFormatSize(3)"
name: "sdl_calculategputextureformatsize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_calculategputextureformatsize/"
description: "SDL_CalculateGPUTextureFormatSize – Calculate the size in bytes of a texture format with dimensions."
---

<p>SDL_CalculateGPUTextureFormatSize – Calculate the size in bytes of a texture format with dimensions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
Uint32 SDL_CalculateGPUTextureFormatSize(
    SDL_GPUTextureFormat format,
    Uint32 width,
    Uint32 height,
    Uint32 depth_or_layer_count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>a texture format.</dd> 
<dt><i>width</i></dt> 
<dd>width in pixels.</dd> 
<dt><i>height</i></dt> 
<dd>height in pixels.</dd> 
<dt><i>depth_or_layer_count</i></dt> 
<dd>depth for 3D textures or layer count otherwise.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the size of a texture with this format and dimensions.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
