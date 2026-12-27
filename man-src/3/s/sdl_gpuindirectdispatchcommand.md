---
title: "SDL_GPUIndirectDispatchCommand(3)"
name: "sdl_gpuindirectdispatchcommand"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gpuindirectdispatchcommand/"
description: "SDL_GPUIndirectDispatchCommand – A structure specifying the parameters of an indexed dispatch command."
---

<p>SDL_GPUIndirectDispatchCommand – A structure specifying the parameters of an indexed dispatch command.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
typedef struct SDL_GPUIndirectDispatchCommand
{
    Uint32 groupcount_x;  /**&lt; The number of local workgroups to dispatch in the X dimension. */
    Uint32 groupcount_y;  /**&lt; The number of local workgroups to dispatch in the Y dimension. */
    Uint32 groupcount_z;  /**&lt; The number of local workgroups to dispatch in the Z dimension. */
} SDL_GPUIndirectDispatchCommand;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DispatchGPUComputeIndirect</b>(3)</p>
