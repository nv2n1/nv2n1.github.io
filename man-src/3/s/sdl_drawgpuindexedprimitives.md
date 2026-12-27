---
title: "SDL_DrawGPUIndexedPrimitives(3)"
name: "sdl_drawgpuindexedprimitives"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_drawgpuindexedprimitives/"
description: "SDL_DrawGPUIndexedPrimitives – Draws data using bound graphics state with an index buffer and instancing enabled."
---

<p>SDL_DrawGPUIndexedPrimitives – Draws data using bound graphics state with an index buffer and instancing enabled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_DrawGPUIndexedPrimitives(
    SDL_GPURenderPass *render_pass,
    Uint32 num_indices,
    Uint32 num_instances,
    Uint32 first_index,
    Sint32 vertex_offset,
    Uint32 first_instance);</code></pre><h2>DESCRIPTION</h2>
<p>You must not call this function before binding a graphics pipeline.</p>
<p>Note that the <b>first_vertex</b> and <b>first_instance</b> parameters are NOT compatible with built-in vertex/instance ID variables in shaders (for example, SV_VertexID); GPU APIs and shader languages do not define these built-in variables consistently, so if your shader depends on them, the only way to keep behavior consistent and portable is to always pass 0 for the correlating parameter in the draw calls.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>render_pass</i></dt> 
<dd>a render pass handle.</dd> 
<dt><i>num_indices</i></dt> 
<dd>the number of indices to draw per instance.</dd> 
<dt><i>num_instances</i></dt> 
<dd>the number of instances to draw.</dd> 
<dt><i>first_index</i></dt> 
<dd>the starting index within the index buffer.</dd> 
<dt><i>vertex_offset</i></dt> 
<dd>value added to vertex index before indexing into the vertex buffer.</dd> 
<dt><i>first_instance</i></dt> 
<dd>the ID of the first instance to draw.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
