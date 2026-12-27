---
title: "SDL_CopyGPUTextureToTexture(3)"
name: "sdl_copygputexturetotexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_copygputexturetotexture/"
description: "SDL_CopyGPUTextureToTexture – Performs a texture-to-texture copy."
---

<p>SDL_CopyGPUTextureToTexture – Performs a texture-to-texture copy.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_CopyGPUTextureToTexture(
    SDL_GPUCopyPass *copy_pass,
    const SDL_GPUTextureLocation *source,
    const SDL_GPUTextureLocation *destination,
    Uint32 w,
    Uint32 h,
    Uint32 d,
    bool cycle);</code></pre><h2>DESCRIPTION</h2>
<p>This copy occurs on the GPU timeline. You may assume the copy has finished in subsequent commands.</p>
<p>This function does not support copying between depth and color textures. For those, copy the texture to a buffer and then to the destination texture.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>copy_pass</i></dt> 
<dd>a copy pass handle.</dd> 
<dt><i>source</i></dt> 
<dd>a source texture region.</dd> 
<dt><i>destination</i></dt> 
<dd>a destination texture region.</dd> 
<dt><i>w</i></dt> 
<dd>the width of the region to copy.</dd> 
<dt><i>h</i></dt> 
<dd>the height of the region to copy.</dd> 
<dt><i>d</i></dt> 
<dd>the depth of the region to copy.</dd> 
<dt><i>cycle</i></dt> 
<dd>if true, cycles the destination texture if the destination texture is bound, otherwise overwrites the data.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
