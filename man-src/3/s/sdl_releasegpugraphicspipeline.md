---
title: "SDL_ReleaseGPUGraphicsPipeline(3)"
name: "sdl_releasegpugraphicspipeline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_releasegpugraphicspipeline/"
description: "SDL_ReleaseGPUGraphicsPipeline – Frees the given graphics pipeline as soon as it is safe to do so."
---

<p>SDL_ReleaseGPUGraphicsPipeline – Frees the given graphics pipeline as soon as it is safe to do so.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_ReleaseGPUGraphicsPipeline(
    SDL_GPUDevice *device,
    SDL_GPUGraphicsPipeline *graphics_pipeline);</code></pre><h2>DESCRIPTION</h2>
<p>You must not reference the graphics pipeline after calling this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>graphics_pipeline</i></dt> 
<dd>a graphics pipeline to be destroyed.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
