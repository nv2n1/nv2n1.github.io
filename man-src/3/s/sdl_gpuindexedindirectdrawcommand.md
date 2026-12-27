---
title: "SDL_GPUIndexedIndirectDrawCommand(3)"
name: "sdl_gpuindexedindirectdrawcommand"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpuindexedindirectdrawcommand/"
description: "SDL_GPUIndexedIndirectDrawCommand – A structure specifying the parameters of an indexed indirect draw command."
---

<p>SDL_GPUIndexedIndirectDrawCommand – A structure specifying the parameters of an indexed indirect draw command.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUIndexedIndirectDrawCommand
{
    Uint32 num_indices;    /**&lt; The number of indices to draw per instance. */
    Uint32 num_instances;  /**&lt; The number of instances to draw. */
    Uint32 first_index;    /**&lt; The base index within the index buffer. */
    Sint32 vertex_offset;  /**&lt; The value added to the vertex index before indexing into the vertex buffer. */
    Uint32 first_instance; /**&lt; The ID of the first instance to draw. */
} SDL_GPUIndexedIndirectDrawCommand;</code></pre><h2>DESCRIPTION</h2>
<p>Note that the <b>first_vertex</b> and <b>first_instance</b> parameters are NOT compatible with built-in vertex/instance ID variables in shaders (for example, SV_VertexID); GPU APIs and shader languages do not define these built-in variables consistently, so if your shader depends on them, the only way to keep behavior consistent and portable is to always pass 0 for the correlating parameter in the draw calls.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DrawGPUIndexedPrimitivesIndirect</b>(3)</p>
