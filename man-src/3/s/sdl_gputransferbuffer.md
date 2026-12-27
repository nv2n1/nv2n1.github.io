---
title: "SDL_GPUTransferBuffer(3)"
name: "sdl_gputransferbuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gputransferbuffer/"
description: "SDL_GPUTransferBuffer – An opaque handle representing a transfer buffer."
---

<p>SDL_GPUTransferBuffer – An opaque handle representing a transfer buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUTransferBuffer SDL_GPUTransferBuffer;</code></pre><h2>DESCRIPTION</h2>
<p>Used for transferring data to and from the device.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUTransferBuffer</b>(3), <b>SDL_MapGPUTransferBuffer</b>(3), <b>SDL_UnmapGPUTransferBuffer</b>(3), <b>SDL_UploadToGPUBuffer</b>(3), <b>SDL_UploadToGPUTexture</b>(3), <b>SDL_DownloadFromGPUBuffer</b>(3), <b>SDL_DownloadFromGPUTexture</b>(3), <b>SDL_ReleaseGPUTransferBuffer</b>(3)</p>
