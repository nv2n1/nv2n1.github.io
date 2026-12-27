---
title: "SDL_BeginGPUCopyPass(3)"
name: "sdl_begingpucopypass"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_begingpucopypass/"
description: "SDL_BeginGPUCopyPass – Begins a copy pass on a command buffer."
---

<p>SDL_BeginGPUCopyPass – Begins a copy pass on a command buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUCopyPass * SDL_BeginGPUCopyPass(
    SDL_GPUCommandBuffer *command_buffer);</code></pre><h2>DESCRIPTION</h2>
<p>All operations related to copying to or from buffers or textures take place inside a copy pass. You must not begin another copy pass, or a render pass or compute pass before ending the copy pass.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>command_buffer</i></dt> 
<dd>a command buffer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a copy pass handle.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_EndGPUCopyPass</b>(3)</p>
