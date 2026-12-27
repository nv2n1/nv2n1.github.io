---
title: "SDL_ReleaseGPUBuffer(3)"
name: "sdl_releasegpubuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_releasegpubuffer/"
description: "SDL_ReleaseGPUBuffer – Frees the given buffer as soon as it is safe to do so."
---

<p>SDL_ReleaseGPUBuffer – Frees the given buffer as soon as it is safe to do so.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_ReleaseGPUBuffer(
    SDL_GPUDevice *device,
    SDL_GPUBuffer *buffer);</code></pre><h2>DESCRIPTION</h2>
<p>You must not reference the buffer after calling this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>buffer</i></dt> 
<dd>a buffer to be destroyed.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
