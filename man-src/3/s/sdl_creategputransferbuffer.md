---
title: "SDL_CreateGPUTransferBuffer(3)"
name: "sdl_creategputransferbuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_creategputransferbuffer/"
description: "SDL_CreateGPUTransferBuffer – Creates a transfer buffer to be used when uploading to or downloading from graphics resources."
---

<p>SDL_CreateGPUTransferBuffer – Creates a transfer buffer to be used when uploading to or downloading from graphics resources.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUTransferBuffer * SDL_CreateGPUTransferBuffer(
    SDL_GPUDevice *device,
    const SDL_GPUTransferBufferCreateInfo *createinfo);</code></pre><h2>DESCRIPTION</h2>
<p>Download buffers can be particularly expensive to create, so it is good practice to reuse them if data will be downloaded regularly.</p>
<p>There are optional properties that can be provided through <b>props</b>. These are the supported properties:</p>
<p>• <b>SDL_PROP_GPU_TRANSFERBUFFER_CREATE_NAME_STRING</b>: a name that can be displayed in debugging tools.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU Context.</dd> 
<dt><i>createinfo</i></dt> 
<dd>a struct describing the state of the transfer buffer to create.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a transfer buffer on success, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_UploadToGPUBuffer</b>(3), <b>SDL_DownloadFromGPUBuffer</b>(3), <b>SDL_UploadToGPUTexture</b>(3), <b>SDL_DownloadFromGPUTexture</b>(3), <b>SDL_ReleaseGPUTransferBuffer</b>(3)</p>
