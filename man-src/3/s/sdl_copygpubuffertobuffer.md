---
title: "SDL_CopyGPUBufferToBuffer(3)"
name: "sdl_copygpubuffertobuffer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_copygpubuffertobuffer/"
description: "SDL_CopyGPUBufferToBuffer – Performs a buffer-to-buffer copy."
---

<p>SDL_CopyGPUBufferToBuffer – Performs a buffer-to-buffer copy.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_CopyGPUBufferToBuffer(
    SDL_GPUCopyPass *copy_pass,
    const SDL_GPUBufferLocation *source,
    const SDL_GPUBufferLocation *destination,
    Uint32 size,
    bool cycle);</code></pre><h2>DESCRIPTION</h2>
<p>This copy occurs on the GPU timeline. You may assume the copy has finished in subsequent commands.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>copy_pass</i></dt> 
<dd>a copy pass handle.</dd> 
<dt><i>source</i></dt> 
<dd>the buffer and offset to copy from.</dd> 
<dt><i>destination</i></dt> 
<dd>the buffer and offset to copy to.</dd> 
<dt><i>size</i></dt> 
<dd>the length of the buffer to copy.</dd> 
<dt><i>cycle</i></dt> 
<dd>if true, cycles the destination buffer if it is already bound, otherwise overwrites the data.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
