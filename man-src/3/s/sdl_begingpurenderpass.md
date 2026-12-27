---
title: "SDL_BeginGPURenderPass(3)"
name: "sdl_begingpurenderpass"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_begingpurenderpass/"
description: "SDL_BeginGPURenderPass – Begins a render pass on a command buffer."
---

<p>SDL_BeginGPURenderPass – Begins a render pass on a command buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPURenderPass * SDL_BeginGPURenderPass(
    SDL_GPUCommandBuffer *command_buffer,
    const SDL_GPUColorTargetInfo *color_target_infos,
    Uint32 num_color_targets,
    const SDL_GPUDepthStencilTargetInfo *depth_stencil_target_info);</code></pre><h2>DESCRIPTION</h2>
<p>A render pass consists of a set of texture subresources (or depth slices in the 3D texture case) which will be rendered to during the render pass, along with corresponding clear values and load/store operations. All operations related to graphics pipelines must take place inside of a render pass. A default viewport and scissor state are automatically set when this is called. You cannot begin another render pass, or begin a compute pass or copy pass until you have ended the render pass.</p>
<p>Using <b>SDL_GPU_LOADOP_LOAD</b> before any contents have been written to the texture subresource will result in undefined behavior. <b>SDL_GPU_LOADOP_CLEAR</b> will set the contents of the texture subresource to a single value before any rendering is performed. It's fine to do an empty render pass using <b>SDL_GPU_STOREOP_STORE</b> to clear a texture, but in general it's better to think of clearing not as an independent operation but as something that's done as the beginning of a render pass.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>command_buffer</i></dt> 
<dd>a command buffer.</dd> 
<dt><i>color_target_infos</i></dt> 
<dd>an array of texture subresources with corresponding clear values and load/store ops.</dd> 
<dt><i>num_color_targets</i></dt> 
<dd>the number of color targets in the color_target_infos array.</dd> 
<dt><i>depth_stencil_target_info</i></dt> 
<dd>a texture subresource with corresponding clear value and load/store ops, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a render pass handle.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_EndGPURenderPass</b>(3)</p>
