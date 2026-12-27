---
title: "SDL_UploadToGPUBuffer(3)"
name: "sdl_uploadtogpubuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_uploadtogpubuffer/"
description: "SDL_UploadToGPUBuffer – Uploads data from a transfer buffer to a buffer."
---

<p>SDL_UploadToGPUBuffer – Uploads data from a transfer buffer to a buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_UploadToGPUBuffer(
    SDL_GPUCopyPass *copy_pass,
    const SDL_GPUTransferBufferLocation *source,
    const SDL_GPUBufferRegion *destination,
    bool cycle);</code></pre><h2>DESCRIPTION</h2>
<p>The upload occurs on the GPU timeline. You may assume that the upload has finished in subsequent commands.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>copy_pass</i></dt> 
<dd>a copy pass handle.</dd> 
<dt><i>source</i></dt> 
<dd>the source transfer buffer with offset.</dd> 
<dt><i>destination</i></dt> 
<dd>the destination buffer with offset and size.</dd> 
<dt><i>cycle</i></dt> 
<dd>if true, cycles the buffer if it is already bound, otherwise overwrites the data.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
