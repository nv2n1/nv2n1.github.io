---
title: "SDL_ReleaseGPUTransferBuffer(3)"
name: "sdl_releasegputransferbuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_releasegputransferbuffer/"
description: "SDL_ReleaseGPUTransferBuffer – Frees the given transfer buffer as soon as it is safe to do so."
---

<p>SDL_ReleaseGPUTransferBuffer – Frees the given transfer buffer as soon as it is safe to do so.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_ReleaseGPUTransferBuffer(
    SDL_GPUDevice *device,
    SDL_GPUTransferBuffer *transfer_buffer);</code></pre><h2>DESCRIPTION</h2>
<p>You must not reference the transfer buffer after calling this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>transfer_buffer</i></dt> 
<dd>a transfer buffer to be destroyed.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
