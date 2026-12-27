---
title: "SDL_SetGPUBlendConstants(3)"
name: "sdl_setgpublendconstants"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setgpublendconstants/"
description: "SDL_SetGPUBlendConstants – Sets the current blend constants on a command buffer."
---

<p>SDL_SetGPUBlendConstants – Sets the current blend constants on a command buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_SetGPUBlendConstants(
    SDL_GPURenderPass *render_pass,
    SDL_FColor blend_constants);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>render_pass</i></dt> 
<dd>a render pass handle.</dd> 
<dt><i>blend_constants</i></dt> 
<dd>the blend constant color.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GPU_BLENDFACTOR_CONSTANT_COLOR</b>(3), <b>SDL_GPU_BLENDFACTOR_ONE_MINUS_CONSTANT_COLOR</b>(3)</p>
