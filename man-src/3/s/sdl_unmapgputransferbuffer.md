---
title: "SDL_UnmapGPUTransferBuffer(3)"
name: "sdl_unmapgputransferbuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unmapgputransferbuffer/"
description: "SDL_UnmapGPUTransferBuffer – Unmaps a previously mapped transfer buffer."
---

<p>SDL_UnmapGPUTransferBuffer – Unmaps a previously mapped transfer buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_UnmapGPUTransferBuffer(
    SDL_GPUDevice *device,
    SDL_GPUTransferBuffer *transfer_buffer);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>transfer_buffer</i></dt> 
<dd>a previously mapped transfer buffer.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
