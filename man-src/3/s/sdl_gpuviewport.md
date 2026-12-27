---
title: "SDL_GPUViewport(3)"
name: "sdl_gpuviewport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpuviewport/"
description: "SDL_GPUViewport – A structure specifying a viewport."
---

<p>SDL_GPUViewport – A structure specifying a viewport.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUViewport
{
    float x;          /**&lt; The left offset of the viewport. */
    float y;          /**&lt; The top offset of the viewport. */
    float w;          /**&lt; The width of the viewport. */
    float h;          /**&lt; The height of the viewport. */
    float min_depth;  /**&lt; The minimum depth of the viewport. */
    float max_depth;  /**&lt; The maximum depth of the viewport. */
} SDL_GPUViewport;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetGPUViewport</b>(3)</p>
