---
title: "SDL_BindGPUFragmentStorageTextures(3)"
name: "sdl_bindgpufragmentstoragetextures"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_bindgpufragmentstoragetextures/"
description: "SDL_BindGPUFragmentStorageTextures – Binds storage textures for use on the fragment shader."
---

<p>SDL_BindGPUFragmentStorageTextures – Binds storage textures for use on the fragment shader.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_BindGPUFragmentStorageTextures(
    SDL_GPURenderPass *render_pass,
    Uint32 first_slot,
    SDL_GPUTexture *const *storage_textures,
    Uint32 num_bindings);</code></pre><h2>DESCRIPTION</h2>
<p>These textures must have been created with <b>SDL_GPU_TEXTUREUSAGE_GRAPHICS_STORAGE_READ</b>.</p>
<p>Be sure your shader is set up according to the requirements documented in <b>SDL_CreateGPUShader</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>render_pass</i></dt> 
<dd>a render pass handle.</dd> 
<dt><i>first_slot</i></dt> 
<dd>the fragment storage texture slot to begin binding from.</dd> 
<dt><i>storage_textures</i></dt> 
<dd>an array of storage textures.</dd> 
<dt><i>num_bindings</i></dt> 
<dd>the number of storage textures to bind from the array.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUShader</b>(3)</p>
