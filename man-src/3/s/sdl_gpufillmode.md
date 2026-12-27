---
title: "SDL_GPUFillMode(3)"
name: "sdl_gpufillmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpufillmode/"
description: "SDL_GPUFillMode – Specifies the fill mode of the graphics pipeline."
---

<p>SDL_GPUFillMode – Specifies the fill mode of the graphics pipeline.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUFillMode
{
    SDL_GPU_FILLMODE_FILL,  /**&lt; Polygons will be rendered via rasterization. */
    SDL_GPU_FILLMODE_LINE   /**&lt; Polygon edges will be drawn as line segments. */
} SDL_GPUFillMode;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUGraphicsPipeline</b>(3)</p>
