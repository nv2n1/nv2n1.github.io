---
title: "SDL_SetGPUBufferName(3)"
name: "sdl_setgpubuffername"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setgpubuffername/"
description: "SDL_SetGPUBufferName – Sets an arbitrary string constant to label a buffer."
---

<p>SDL_SetGPUBufferName – Sets an arbitrary string constant to label a buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_SetGPUBufferName(
    SDL_GPUDevice *device,
    SDL_GPUBuffer *buffer,
    const char *text);</code></pre><h2>DESCRIPTION</h2>
<p>You should use <b>SDL_PROP_GPU_BUFFER_CREATE_NAME_STRING</b> with <b>SDL_CreateGPUBuffer</b> instead of this function to avoid thread safety issues.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU Context.</dd> 
<dt><i>buffer</i></dt> 
<dd>a buffer to attach the name to.</dd> 
<dt><i>text</i></dt> 
<dd>a UTF-8 string constant to mark as the name of the buffer.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function is not thread safe, you must make sure the buffer is not simultaneously used by any other thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUBuffer</b>(3)</p>
