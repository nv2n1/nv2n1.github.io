---
title: "SDL_SetGPUScissor(3)"
name: "sdl_setgpuscissor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setgpuscissor/"
description: "SDL_SetGPUScissor – Sets the current scissor state on a command buffer."
---

<p>SDL_SetGPUScissor – Sets the current scissor state on a command buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_SetGPUScissor(
    SDL_GPURenderPass *render_pass,
    const SDL_Rect *scissor);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>render_pass</i></dt> 
<dd>a render pass handle.</dd> 
<dt><i>scissor</i></dt> 
<dd>the scissor area to set.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
