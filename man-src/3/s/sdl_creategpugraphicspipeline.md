---
title: "SDL_CreateGPUGraphicsPipeline(3)"
name: "sdl_creategpugraphicspipeline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_creategpugraphicspipeline/"
description: "SDL_CreateGPUGraphicsPipeline – Creates a pipeline object to be used in a graphics workflow."
---

<p>SDL_CreateGPUGraphicsPipeline – Creates a pipeline object to be used in a graphics workflow.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUGraphicsPipeline * SDL_CreateGPUGraphicsPipeline(
    SDL_GPUDevice *device,
    const SDL_GPUGraphicsPipelineCreateInfo *createinfo);</code></pre><h2>DESCRIPTION</h2>
<p>There are optional properties that can be provided through <b>props</b>. These are the supported properties:</p>
<p>• <b>SDL_PROP_GPU_GRAPHICSPIPELINE_CREATE_NAME_STRING</b>: a name that can be displayed in debugging tools.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU Context.</dd> 
<dt><i>createinfo</i></dt> 
<dd>a struct describing the state of the graphics pipeline to create.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a graphics pipeline object on success, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUShader</b>(3), <b>SDL_BindGPUGraphicsPipeline</b>(3), <b>SDL_ReleaseGPUGraphicsPipeline</b>(3)</p>
