---
title: "SDL_PushGPUDebugGroup(3)"
name: "sdl_pushgpudebuggroup"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pushgpudebuggroup/"
description: "SDL_PushGPUDebugGroup – Begins a debug group with an arbitrary name."
---

<p>SDL_PushGPUDebugGroup – Begins a debug group with an arbitrary name.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_PushGPUDebugGroup(
    SDL_GPUCommandBuffer *command_buffer,
    const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>Used for denoting groups of calls when viewing the command buffer callstream in a graphics debugging tool.</p>
<p>Each call to <b>SDL_PushGPUDebugGroup</b> must have a corresponding call to <b>SDL_PopGPUDebugGroup</b>.</p>
<p>On Direct3D 12, using <b>SDL_PushGPUDebugGroup</b> requires WinPixEventRuntime.dll to be in your PATH or in the same directory as your executable. See <br/> ⟨URL: ⟩ for instructions on how to obtain it.</p>
<p>On some backends (e.g. Metal), pushing a debug group during a render/blit/compute pass will create a group that is scoped to the native pass rather than the command buffer. For best results, if you push a debug group during a pass, always pop it in the same pass.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>command_buffer</i></dt> 
<dd>a command buffer.</dd> 
<dt><i>name</i></dt> 
<dd>a UTF-8 string constant that names the group.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_PopGPUDebugGroup</b>(3)</p>
