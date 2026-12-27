---
title: "SDL_DrawGPUIndexedPrimitivesIndirect(3)"
name: "sdl_drawgpuindexedprimitivesindirect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_drawgpuindexedprimitivesindirect/"
description: "SDL_DrawGPUIndexedPrimitivesIndirect – Draws data using bound graphics state with an index buffer enabled and with draw parameters set from a buffer."
---

<p>SDL_DrawGPUIndexedPrimitivesIndirect – Draws data using bound graphics state with an index buffer enabled and with draw parameters set from a buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_DrawGPUIndexedPrimitivesIndirect(
    SDL_GPURenderPass *render_pass,
    SDL_GPUBuffer *buffer,
    Uint32 offset,
    Uint32 draw_count);</code></pre><h2>DESCRIPTION</h2>
<p>The buffer must consist of tightly-packed draw parameter sets that each match the layout of <b>SDL_GPUIndexedIndirectDrawCommand</b>. You must not call this function before binding a graphics pipeline.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>render_pass</i></dt> 
<dd>a render pass handle.</dd> 
<dt><i>buffer</i></dt> 
<dd>a buffer containing draw parameters.</dd> 
<dt><i>offset</i></dt> 
<dd>the offset to start reading from the draw buffer.</dd> 
<dt><i>draw_count</i></dt> 
<dd>the number of draw parameter sets that should be read from the draw buffer.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
