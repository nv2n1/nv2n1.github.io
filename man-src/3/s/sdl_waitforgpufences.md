---
title: "SDL_WaitForGPUFences(3)"
name: "sdl_waitforgpufences"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_waitforgpufences/"
description: "SDL_WaitForGPUFences – Blocks the thread until the given fences are signaled."
---

<p>SDL_WaitForGPUFences – Blocks the thread until the given fences are signaled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_WaitForGPUFences(
    SDL_GPUDevice *device,
    bool wait_all,
    SDL_GPUFence *const *fences,
    Uint32 num_fences);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>wait_all</i></dt> 
<dd>if 0, wait for any fence to be signaled, if 1, wait for all fences to be signaled.</dd> 
<dt><i>fences</i></dt> 
<dd>an array of fences to wait on.</dd> 
<dt><i>num_fences</i></dt> 
<dd>the number of fences in the fences array.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SubmitGPUCommandBufferAndAcquireFence</b>(3), <b>SDL_WaitForGPUIdle</b>(3)</p>
