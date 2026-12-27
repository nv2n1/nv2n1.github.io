---
title: "SDL_GPUTextureFormatTexelBlockSize(3)"
name: "sdl_gputextureformattexelblocksize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputextureformattexelblocksize/"
description: "SDL_GPUTextureFormatTexelBlockSize – Obtains the texel block size for a texture format."
---

<p>SDL_GPUTextureFormatTexelBlockSize – Obtains the texel block size for a texture format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
Uint32 SDL_GPUTextureFormatTexelBlockSize(
    SDL_GPUTextureFormat format);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>the texture format you want to know the texel size of.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the texel block size of the texture format.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_UploadToGPUTexture</b>(3)</p>
