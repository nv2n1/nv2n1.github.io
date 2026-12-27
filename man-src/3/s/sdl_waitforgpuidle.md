---
title: "SDL_WaitForGPUIdle(3)"
name: "sdl_waitforgpuidle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_waitforgpuidle/"
description: "SDL_WaitForGPUIdle – Blocks the thread until the GPU is completely idle."
---

<p>SDL_WaitForGPUIdle – Blocks the thread until the GPU is completely idle.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
bool SDL_WaitForGPUIdle(
    SDL_GPUDevice *device);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_WaitForGPUFences</b>(3)</p>
