---
title: "SDL_DownloadFromGPUTexture(3)"
name: "sdl_downloadfromgputexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_downloadfromgputexture/"
description: "SDL_DownloadFromGPUTexture – Copies data from a texture to a transfer buffer on the GPU timeline."
---

<p>SDL_DownloadFromGPUTexture – Copies data from a texture to a transfer buffer on the GPU timeline.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_DownloadFromGPUTexture(
    SDL_GPUCopyPass *copy_pass,
    const SDL_GPUTextureRegion *source,
    const SDL_GPUTextureTransferInfo *destination);</code></pre><h2>DESCRIPTION</h2>
<p>This data is not guaranteed to be copied until the command buffer fence is signaled.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>copy_pass</i></dt> 
<dd>a copy pass handle.</dd> 
<dt><i>source</i></dt> 
<dd>the source texture region.</dd> 
<dt><i>destination</i></dt> 
<dd>the destination transfer buffer with image layout information.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
