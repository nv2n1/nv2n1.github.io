---
title: "SDL_BindGPUGraphicsPipeline(3)"
name: "sdl_bindgpugraphicspipeline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_bindgpugraphicspipeline/"
description: "SDL_BindGPUGraphicsPipeline – Binds a graphics pipeline on a render pass to be used in rendering."
---

<p>SDL_BindGPUGraphicsPipeline – Binds a graphics pipeline on a render pass to be used in rendering.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_BindGPUGraphicsPipeline(
    SDL_GPURenderPass *render_pass,
    SDL_GPUGraphicsPipeline *graphics_pipeline);</code></pre><h2>DESCRIPTION</h2>
<p>A graphics pipeline must be bound before making any draw calls.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>render_pass</i></dt> 
<dd>a render pass handle.</dd> 
<dt><i>graphics_pipeline</i></dt> 
<dd>the graphics pipeline to bind.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
