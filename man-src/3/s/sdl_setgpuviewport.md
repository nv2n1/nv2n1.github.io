---
title: "SDL_SetGPUViewport(3)"
name: "sdl_setgpuviewport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setgpuviewport/"
description: "SDL_SetGPUViewport – Sets the current viewport state on a command buffer."
---

<p>SDL_SetGPUViewport – Sets the current viewport state on a command buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_SetGPUViewport(
    SDL_GPURenderPass *render_pass,
    const SDL_GPUViewport *viewport);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>render_pass</i></dt> 
<dd>a render pass handle.</dd> 
<dt><i>viewport</i></dt> 
<dd>the viewport to set.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
