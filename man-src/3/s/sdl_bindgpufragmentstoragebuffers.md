---
title: "SDL_BindGPUFragmentStorageBuffers(3)"
name: "sdl_bindgpufragmentstoragebuffers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_bindgpufragmentstoragebuffers/"
description: "SDL_BindGPUFragmentStorageBuffers – Binds storage buffers for use on the fragment shader."
---

<p>SDL_BindGPUFragmentStorageBuffers – Binds storage buffers for use on the fragment shader.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
void SDL_BindGPUFragmentStorageBuffers(
    SDL_GPURenderPass *render_pass,
    Uint32 first_slot,
    SDL_GPUBuffer *const *storage_buffers,
    Uint32 num_bindings);</code></pre><h2>DESCRIPTION</h2>
<p>These buffers must have been created with <b>SDL_GPU_BUFFERUSAGE_GRAPHICS_STORAGE_READ</b>.</p>
<p>Be sure your shader is set up according to the requirements documented in <b>SDL_CreateGPUShader</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>render_pass</i></dt> 
<dd>a render pass handle.</dd> 
<dt><i>first_slot</i></dt> 
<dd>the fragment storage buffer slot to begin binding from.</dd> 
<dt><i>storage_buffers</i></dt> 
<dd>an array of storage buffers.</dd> 
<dt><i>num_bindings</i></dt> 
<dd>the number of storage buffers to bind from the array.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUShader</b>(3)</p>
