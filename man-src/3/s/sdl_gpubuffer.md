---
title: "SDL_GPUBuffer(3)"
name: "sdl_gpubuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpubuffer/"
description: "SDL_GPUBuffer – An opaque handle representing a buffer."
---

<p>SDL_GPUBuffer – An opaque handle representing a buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUBuffer SDL_GPUBuffer;</code></pre><h2>DESCRIPTION</h2>
<p>Used for vertices, indices, indirect draw commands, and general compute data.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUBuffer</b>(3), <b>SDL_UploadToGPUBuffer</b>(3), <b>SDL_DownloadFromGPUBuffer</b>(3), <b>SDL_CopyGPUBufferToBuffer</b>(3), <b>SDL_BindGPUVertexBuffers</b>(3), <b>SDL_BindGPUIndexBuffer</b>(3), <b>SDL_BindGPUVertexStorageBuffers</b>(3), <b>SDL_BindGPUFragmentStorageBuffers</b>(3), <b>SDL_DrawGPUPrimitivesIndirect</b>(3), <b>SDL_DrawGPUIndexedPrimitivesIndirect</b>(3), <b>SDL_BindGPUComputeStorageBuffers</b>(3), <b>SDL_DispatchGPUComputeIndirect</b>(3), <b>SDL_ReleaseGPUBuffer</b>(3)</p>
