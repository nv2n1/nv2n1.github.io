---
title: "SDL_GPUTextureSupportsFormat(3)"
name: "sdl_gputexturesupportsformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputexturesupportsformat/"
description: "SDL_GPUTextureSupportsFormat – Determines whether a texture format is supported for a given type and usage."
---

<p>SDL_GPUTextureSupportsFormat – Determines whether a texture format is supported for a given type and usage.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_GPUTextureSupportsFormat(
    SDL_GPUDevice *device,
    SDL_GPUTextureFormat format,
    SDL_GPUTextureType type,
    SDL_GPUTextureUsageFlags usage);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>format</i></dt> 
<dd>the texture format to check.</dd> 
<dt><i>type</i></dt> 
<dd>the type of texture (2D, 3D, Cube).</dd> 
<dt><i>usage</i></dt> 
<dd>a bitmask of all usage scenarios to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns whether the texture format is supported for this type and usage.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
