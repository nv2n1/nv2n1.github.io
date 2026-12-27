---
title: "SDL_SetGPUStencilReference(3)"
name: "sdl_setgpustencilreference"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setgpustencilreference/"
description: "SDL_SetGPUStencilReference – Sets the current stencil reference value on a command buffer."
---

<p>SDL_SetGPUStencilReference – Sets the current stencil reference value on a command buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_SetGPUStencilReference(
    SDL_GPURenderPass *render_pass,
    Uint8 reference);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>render_pass</i></dt> 
<dd>a render pass handle.</dd> 
<dt><i>reference</i></dt> 
<dd>the stencil reference value to set.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
