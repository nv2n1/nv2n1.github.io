---
title: "SDL_GPUFrontFace(3)"
name: "sdl_gpufrontface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpufrontface/"
description: "SDL_GPUFrontFace – Specifies the vertex winding that will cause a triangle to be determined to be front-facing."
---

<p>SDL_GPUFrontFace – Specifies the vertex winding that will cause a triangle to be determined to be front-facing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUFrontFace
{
    SDL_GPU_FRONTFACE_COUNTER_CLOCKWISE,  /**&lt; A triangle with counter-clockwise vertex winding will be considered front-facing. */
    SDL_GPU_FRONTFACE_CLOCKWISE           /**&lt; A triangle with clockwise vertex winding will be considered front-facing. */
} SDL_GPUFrontFace;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUGraphicsPipeline</b>(3)</p>
