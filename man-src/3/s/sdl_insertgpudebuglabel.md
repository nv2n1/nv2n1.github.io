---
title: "SDL_InsertGPUDebugLabel(3)"
name: "sdl_insertgpudebuglabel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_insertgpudebuglabel/"
description: "SDL_InsertGPUDebugLabel – Inserts an arbitrary string label into the command buffer callstream."
---

<p>SDL_InsertGPUDebugLabel – Inserts an arbitrary string label into the command buffer callstream.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_InsertGPUDebugLabel(
    SDL_GPUCommandBuffer *command_buffer,
    const char *text);</code></pre><h2>DESCRIPTION</h2>
<p>Useful for debugging.</p>
<p>On Direct3D 12, using <b>SDL_InsertGPUDebugLabel</b> requires WinPixEventRuntime.dll to be in your PATH or in the same directory as your executable. See <br/> ⟨URL: ⟩ for instructions on how to obtain it.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>command_buffer</i></dt> 
<dd>a command buffer.</dd> 
<dt><i>text</i></dt> 
<dd>a UTF-8 string constant to insert as the label.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
