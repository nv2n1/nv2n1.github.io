---
title: "SDL_BeginGPUComputePass(3)"
name: "sdl_begingpucomputepass"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_begingpucomputepass/"
description: "SDL_BeginGPUComputePass – Begins a compute pass on a command buffer."
---

<p>SDL_BeginGPUComputePass – Begins a compute pass on a command buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUComputePass * SDL_BeginGPUComputePass(
    SDL_GPUCommandBuffer *command_buffer,
    const SDL_GPUStorageTextureReadWriteBinding *storage_texture_bindings,
    Uint32 num_storage_texture_bindings,
    const SDL_GPUStorageBufferReadWriteBinding *storage_buffer_bindings,
    Uint32 num_storage_buffer_bindings);</code></pre><h2>DESCRIPTION</h2>
<p>A compute pass is defined by a set of texture subresources and buffers that may be written to by compute pipelines. These textures and buffers must have been created with the COMPUTE_STORAGE_WRITE bit or the COMPUTE_STORAGE_SIMULTANEOUS_READ_WRITE bit. If you do not create a texture with COMPUTE_STORAGE_SIMULTANEOUS_READ_WRITE, you must not read from the texture in the compute pass. All operations related to compute pipelines must take place inside of a compute pass. You must not begin another compute pass, or a render pass or copy pass before ending the compute pass.</p>
<p>A VERY IMPORTANT NOTE - Reads and writes in compute passes are NOT implicitly synchronized. This means you may cause data races by both reading and writing a resource region in a compute pass, or by writing multiple times to a resource region. If your compute work depends on reading the completed output from a previous dispatch, you MUST end the current compute pass and begin a new one before you can safely access the data. Otherwise you will receive unexpected results. Reading and writing a texture in the same compute pass is only supported by specific texture formats. Make sure you check the format support!</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>command_buffer</i></dt> 
<dd>a command buffer.</dd> 
<dt><i>storage_texture_bindings</i></dt> 
<dd>an array of writeable storage texture binding structs.</dd> 
<dt><i>num_storage_texture_bindings</i></dt> 
<dd>the number of storage textures to bind from the array.</dd> 
<dt><i>storage_buffer_bindings</i></dt> 
<dd>an array of writeable storage buffer binding structs.</dd> 
<dt><i>num_storage_buffer_bindings</i></dt> 
<dd>the number of storage buffers to bind from the array.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a compute pass handle.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_EndGPUComputePass</b>(3)</p>
