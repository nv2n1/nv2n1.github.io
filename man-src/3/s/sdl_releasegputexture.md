---
title: "SDL_ReleaseGPUTexture(3)"
name: "sdl_releasegputexture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_releasegputexture/"
description: "SDL_ReleaseGPUTexture – Frees the given texture as soon as it is safe to do so."
---

<p>SDL_ReleaseGPUTexture – Frees the given texture as soon as it is safe to do so.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_ReleaseGPUTexture(
    SDL_GPUDevice *device,
    SDL_GPUTexture *texture);</code></pre><h2>DESCRIPTION</h2>
<p>You must not reference the texture after calling this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>texture</i></dt> 
<dd>a texture to be destroyed.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
