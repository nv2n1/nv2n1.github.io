---
title: "SDL_CreateGPUBuffer(3)"
name: "sdl_creategpubuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_creategpubuffer/"
description: "SDL_CreateGPUBuffer – Creates a buffer object to be used in graphics or compute workflows."
---

<p>SDL_CreateGPUBuffer – Creates a buffer object to be used in graphics or compute workflows.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUBuffer * SDL_CreateGPUBuffer(
    SDL_GPUDevice *device,
    const SDL_GPUBufferCreateInfo *createinfo);</code></pre><h2>DESCRIPTION</h2>
<p>The contents of this buffer are undefined until data is written to the buffer.</p>
<p>Note that certain combinations of usage flags are invalid. For example, a buffer cannot have both the VERTEX and INDEX flags.</p>
<p>If you use a STORAGE flag, the data in the buffer must respect std140 layout conventions. In practical terms this means you must ensure that vec3 and vec4 fields are 16-byte aligned.</p>
<p>For better understanding of underlying concepts and memory management with SDL GPU API, you may refer <br/> ⟨URL: ⟩ .</p>
<p>There are optional properties that can be provided through <b>props</b>. These are the supported properties:</p>
<p>• <b>SDL_PROP_GPU_BUFFER_CREATE_NAME_STRING</b>: a name that can be displayed in debugging tools.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU Context.</dd> 
<dt><i>createinfo</i></dt> 
<dd>a struct describing the state of the buffer to create.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a buffer object on success, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_UploadToGPUBuffer</b>(3), <b>SDL_DownloadFromGPUBuffer</b>(3), <b>SDL_CopyGPUBufferToBuffer</b>(3), <b>SDL_BindGPUVertexBuffers</b>(3), <b>SDL_BindGPUIndexBuffer</b>(3), <b>SDL_BindGPUVertexStorageBuffers</b>(3), <b>SDL_BindGPUFragmentStorageBuffers</b>(3), <b>SDL_DrawGPUPrimitivesIndirect</b>(3), <b>SDL_DrawGPUIndexedPrimitivesIndirect</b>(3), <b>SDL_BindGPUComputeStorageBuffers</b>(3), <b>SDL_DispatchGPUComputeIndirect</b>(3), <b>SDL_ReleaseGPUBuffer</b>(3)</p>
