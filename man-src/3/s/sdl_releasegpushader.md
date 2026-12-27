---
title: "SDL_ReleaseGPUShader(3)"
name: "sdl_releasegpushader"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_releasegpushader/"
description: "SDL_ReleaseGPUShader – Frees the given shader as soon as it is safe to do so."
---

<p>SDL_ReleaseGPUShader – Frees the given shader as soon as it is safe to do so.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_ReleaseGPUShader(
    SDL_GPUDevice *device,
    SDL_GPUShader *shader);</code></pre><h2>DESCRIPTION</h2>
<p>You must not reference the shader after calling this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU context.</dd> 
<dt><i>shader</i></dt> 
<dd>a shader to be destroyed.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
