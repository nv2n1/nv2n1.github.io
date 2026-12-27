---
title: "SDL_DestroyGPUDevice(3)"
name: "sdl_destroygpudevice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroygpudevice/"
description: "SDL_DestroyGPUDevice – Destroys a GPU context previously returned by SDL_CreateGPUDevice."
---

<p>SDL_DestroyGPUDevice – Destroys a GPU context previously returned by <b>SDL_CreateGPUDevice</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_DestroyGPUDevice(SDL_GPUDevice *device);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU Context to destroy.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUDevice</b>(3)</p>
