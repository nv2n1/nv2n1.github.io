---
title: "SDL_SetGPUAllowedFramesInFlight(3)"
name: "sdl_setgpuallowedframesinflight"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setgpuallowedframesinflight/"
description: "SDL_SetGPUAllowedFramesInFlight – Configures the maximum allowed number of frames in flight."
---

<p>SDL_SetGPUAllowedFramesInFlight – Configures the maximum allowed number of frames in flight.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_SetGPUAllowedFramesInFlight(
    SDL_GPUDevice *device,
    Uint32 allowed_frames_in_flight);</code></pre><h2>DESCRIPTION</h2>
<p>The default value when the device is created is 2. This means that after you have submitted 2 frames for presentation, if the GPU has not finished working on the first frame, <b>SDL_AcquireGPUSwapchainTexture</b>() will fill the swapchain texture pointer with NULL, and <b>SDL_WaitAndAcquireGPUSwapchainTexture</b>() will block.</p>
<p>Higher values increase throughput at the expense of visual latency. Lower values decrease visual latency at the expense of throughput.</p>
<p>Note that calling this function will stall and flush the command queue to prevent synchronization issues.</p>
<p>The minimum value of allowed frames in flight is 1, and the maximum is 3.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>allowed_frames_in_flight</i></dt> 
<dd>the maximum number of frames that can be pending on the GPU.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if successful, false on error; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
