---
title: "SDL_GPUTextureSupportsSampleCount(3)"
name: "sdl_gputexturesupportssamplecount"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputexturesupportssamplecount/"
description: "SDL_GPUTextureSupportsSampleCount – Determines if a sample count for a texture format is supported."
---

<p>SDL_GPUTextureSupportsSampleCount – Determines if a sample count for a texture format is supported.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_GPUTextureSupportsSampleCount(
    SDL_GPUDevice *device,
    SDL_GPUTextureFormat format,
    SDL_GPUSampleCount sample_count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>format</i></dt> 
<dd>the texture format to check.</dd> 
<dt><i>sample_count</i></dt> 
<dd>the sample count to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns whether the sample count is supported for this texture format.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
