---
title: "SDL_BlitGPUTexture(3)"
name: "sdl_blitgputexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_blitgputexture/"
description: "SDL_BlitGPUTexture – Blits from a source texture region to a destination texture region."
---

<p>SDL_BlitGPUTexture – Blits from a source texture region to a destination texture region.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_BlitGPUTexture(
    SDL_GPUCommandBuffer *command_buffer,
    const SDL_GPUBlitInfo *info);</code></pre><h2>DESCRIPTION</h2>
<p>This function must not be called inside of any pass.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>command_buffer</i></dt> 
<dd>a command buffer.</dd> 
<dt><i>info</i></dt> 
<dd>the blit info struct containing the blit parameters.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
