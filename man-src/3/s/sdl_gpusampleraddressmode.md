---
title: "SDL_GPUSamplerAddressMode(3)"
name: "sdl_gpusampleraddressmode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpusampleraddressmode/"
description: "SDL_GPUSamplerAddressMode – Specifies behavior of texture sampling when the coordinates exceed the 0-1 range."
---

<p>SDL_GPUSamplerAddressMode – Specifies behavior of texture sampling when the coordinates exceed the 0-1 range.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef enum SDL_GPUSamplerAddressMode
{
    SDL_GPU_SAMPLERADDRESSMODE_REPEAT,           /**&lt; Specifies that the coordinates will wrap around. */
    SDL_GPU_SAMPLERADDRESSMODE_MIRRORED_REPEAT,  /**&lt; Specifies that the coordinates will wrap around mirrored. */
    SDL_GPU_SAMPLERADDRESSMODE_CLAMP_TO_EDGE     /**&lt; Specifies that the coordinates will clamp to the 0-1 range. */
} SDL_GPUSamplerAddressMode;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUSampler</b>(3)</p>
