---
title: "SDL_GPUPrimitiveType(3)"
name: "sdl_gpuprimitivetype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpuprimitivetype/"
description: "SDL_GPUPrimitiveType – Specifies the primitive topology of a graphics pipeline."
---

<p>SDL_GPUPrimitiveType – Specifies the primitive topology of a graphics pipeline.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUPrimitiveType
{
    SDL_GPU_PRIMITIVETYPE_TRIANGLELIST,  /**&lt; A series of separate triangles. */
    SDL_GPU_PRIMITIVETYPE_TRIANGLESTRIP, /**&lt; A series of connected triangles. */
    SDL_GPU_PRIMITIVETYPE_LINELIST,      /**&lt; A series of separate lines. */
    SDL_GPU_PRIMITIVETYPE_LINESTRIP,     /**&lt; A series of connected lines. */
    SDL_GPU_PRIMITIVETYPE_POINTLIST      /**&lt; A series of separate points. */
} SDL_GPUPrimitiveType;</code></pre><h2>DESCRIPTION</h2>
<p>If you are using POINTLIST you must include a point size output in the vertex shader.</p>
<p>• For HLSL compiling to SPIRV you must decorate a float output with [[vk::builtin(&quot;PointSize&quot;)]].</p>
<p>• For GLSL you must set the gl_PointSize builtin.</p>
<p>• For MSL you must include a float output with the [[point_size]] decorator.</p>
<p>Note that sized point topology is totally unsupported on D3D12. Any size other than 1 will be ignored. In general, you should avoid using point topology for both compatibility and performance reasons. You WILL regret using it.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUGraphicsPipeline</b>(3)</p>
