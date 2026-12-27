---
title: "SDL_GPUColorComponentFlags(3)"
name: "sdl_gpucolorcomponentflags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpucolorcomponentflags/"
description: "SDL_GPUColorComponentFlags – Specifies which color components are written in a graphics pipeline."
---

<p>SDL_GPUColorComponentFlags – Specifies which color components are written in a graphics pipeline.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef Uint8 SDL_GPUColorComponentFlags;
#define SDL_GPU_COLORCOMPONENT_R (1u &lt;&lt; 0) /**&lt; the red component */
#define SDL_GPU_COLORCOMPONENT_G (1u &lt;&lt; 1) /**&lt; the green component */
#define SDL_GPU_COLORCOMPONENT_B (1u &lt;&lt; 2) /**&lt; the blue component */
#define SDL_GPU_COLORCOMPONENT_A (1u &lt;&lt; 3) /**&lt; the alpha component */</code></pre><h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUGraphicsPipeline</b>(3)</p>
