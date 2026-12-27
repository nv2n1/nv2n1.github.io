---
title: "SDL_UploadToGPUTexture(3)"
name: "sdl_uploadtogputexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_uploadtogputexture/"
description: "SDL_UploadToGPUTexture – Uploads data from a transfer buffer to a texture."
---

<p>SDL_UploadToGPUTexture – Uploads data from a transfer buffer to a texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_UploadToGPUTexture(
    SDL_GPUCopyPass *copy_pass,
    const SDL_GPUTextureTransferInfo *source,
    const SDL_GPUTextureRegion *destination,
    bool cycle);</code></pre><h2>DESCRIPTION</h2>
<p>The upload occurs on the GPU timeline. You may assume that the upload has finished in subsequent commands.</p>
<p>You must align the data in the transfer buffer to a multiple of the texel size of the texture format.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>copy_pass</i></dt> 
<dd>a copy pass handle.</dd> 
<dt><i>source</i></dt> 
<dd>the source transfer buffer with image layout information.</dd> 
<dt><i>destination</i></dt> 
<dd>the destination texture region.</dd> 
<dt><i>cycle</i></dt> 
<dd>if true, cycles the texture if the texture is bound, otherwise overwrites the data.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
