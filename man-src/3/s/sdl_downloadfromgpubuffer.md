---
title: "SDL_DownloadFromGPUBuffer(3)"
name: "sdl_downloadfromgpubuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_downloadfromgpubuffer/"
description: "SDL_DownloadFromGPUBuffer – Copies data from a buffer to a transfer buffer on the GPU timeline."
---

<p>SDL_DownloadFromGPUBuffer – Copies data from a buffer to a transfer buffer on the GPU timeline.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_DownloadFromGPUBuffer(
    SDL_GPUCopyPass *copy_pass,
    const SDL_GPUBufferRegion *source,
    const SDL_GPUTransferBufferLocation *destination);</code></pre><h2>DESCRIPTION</h2>
<p>This data is not guaranteed to be copied until the command buffer fence is signaled.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>copy_pass</i></dt> 
<dd>a copy pass handle.</dd> 
<dt><i>source</i></dt> 
<dd>the source buffer with offset and size.</dd> 
<dt><i>destination</i></dt> 
<dd>the destination transfer buffer with offset.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
