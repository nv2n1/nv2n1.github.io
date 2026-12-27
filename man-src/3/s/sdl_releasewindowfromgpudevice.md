---
title: "SDL_ReleaseWindowFromGPUDevice(3)"
name: "sdl_releasewindowfromgpudevice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_releasewindowfromgpudevice/"
description: "SDL_ReleaseWindowFromGPUDevice – Unclaims a window, destroying its swapchain structure."
---

<p>SDL_ReleaseWindowFromGPUDevice – Unclaims a window, destroying its swapchain structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_ReleaseWindowFromGPUDevice(
    SDL_GPUDevice *device,
    SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>window</i></dt> 
<dd>an <b>SDL_Window</b> that has been claimed.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ClaimWindowForGPUDevice</b>(3)</p>
