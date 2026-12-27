---
title: "SDL_GetPixelFormatFromGPUTextureFormat(3)"
name: "sdl_getpixelformatfromgputextureformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getpixelformatfromgputextureformat/"
description: "SDL_GetPixelFormatFromGPUTextureFormat – Get the SDL pixel format corresponding to a GPU texture format."
---

<p>SDL_GetPixelFormatFromGPUTextureFormat – Get the SDL pixel format corresponding to a GPU texture format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_PixelFormat SDL_GetPixelFormatFromGPUTextureFormat(SDL_GPUTextureFormat format);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>a texture format.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the corresponding pixel format, or <b>SDL_PIXELFORMAT_UNKNOWN</b> if there is no corresponding pixel format.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
