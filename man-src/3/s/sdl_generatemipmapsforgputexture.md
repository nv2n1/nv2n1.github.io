---
title: "SDL_GenerateMipmapsForGPUTexture(3)"
name: "sdl_generatemipmapsforgputexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_generatemipmapsforgputexture/"
description: "SDL_GenerateMipmapsForGPUTexture – Generates mipmaps for the given texture."
---

<p>SDL_GenerateMipmapsForGPUTexture – Generates mipmaps for the given texture.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_GenerateMipmapsForGPUTexture(
    SDL_GPUCommandBuffer *command_buffer,
    SDL_GPUTexture *texture);</code></pre><h2>DESCRIPTION</h2>
<p>This function must not be called inside of any pass.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>command_buffer</i></dt> 
<dd>a command_buffer.</dd> 
<dt><i>texture</i></dt> 
<dd>a texture with more than 1 mip level.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
