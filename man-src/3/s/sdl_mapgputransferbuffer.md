---
title: "SDL_MapGPUTransferBuffer(3)"
name: "sdl_mapgputransferbuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mapgputransferbuffer/"
description: "SDL_MapGPUTransferBuffer – Maps a transfer buffer into application address space."
---

<p>SDL_MapGPUTransferBuffer – Maps a transfer buffer into application address space.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void * SDL_MapGPUTransferBuffer(
    SDL_GPUDevice *device,
    SDL_GPUTransferBuffer *transfer_buffer,
    bool cycle);</code></pre><h2>DESCRIPTION</h2>
<p>You must unmap the transfer buffer before encoding upload commands. The memory is owned by the graphics driver - do NOT call <b>SDL_free</b>() on the returned pointer.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>transfer_buffer</i></dt> 
<dd>a transfer buffer.</dd> 
<dt><i>cycle</i></dt> 
<dd>if true, cycles the transfer buffer if it is already bound.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the address of the mapped transfer buffer memory, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
