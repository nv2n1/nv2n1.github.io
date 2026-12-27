---
title: "SDL_PopGPUDebugGroup(3)"
name: "sdl_popgpudebuggroup"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_popgpudebuggroup/"
description: "SDL_PopGPUDebugGroup – Ends the most-recently pushed debug group."
---

<p>SDL_PopGPUDebugGroup – Ends the most-recently pushed debug group.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_PopGPUDebugGroup(
    SDL_GPUCommandBuffer *command_buffer);</code></pre><h2>DESCRIPTION</h2>
<p>On Direct3D 12, using <b>SDL_PopGPUDebugGroup</b> requires WinPixEventRuntime.dll to be in your PATH or in the same directory as your executable. See <br/> ⟨URL: ⟩ for instructions on how to obtain it.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>command_buffer</i></dt> 
<dd>a command buffer.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_PushGPUDebugGroup</b>(3)</p>
