---
title: "SDL_GetGPUTextureFormatFromPixelFormat(3)"
name: "sdl_getgputextureformatfrompixelformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgputextureformatfrompixelformat/"
description: "SDL_GetGPUTextureFormatFromPixelFormat – Get the GPU texture format corresponding to an SDL pixel format."
---

<p>SDL_GetGPUTextureFormatFromPixelFormat – Get the GPU texture format corresponding to an SDL pixel format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUTextureFormat SDL_GetGPUTextureFormatFromPixelFormat(SDL_PixelFormat format);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>a pixel format.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the corresponding GPU texture format, or <b>SDL_GPU_TEXTUREFORMAT_INVALID</b> if there is no corresponding GPU texture format.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
