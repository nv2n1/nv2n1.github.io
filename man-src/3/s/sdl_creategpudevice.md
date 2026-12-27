---
title: "SDL_CreateGPUDevice(3)"
name: "sdl_creategpudevice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_creategpudevice/"
description: "SDL_CreateGPUDevice – Creates a GPU context."
---

<p>SDL_CreateGPUDevice – Creates a GPU context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUDevice * SDL_CreateGPUDevice(
    SDL_GPUShaderFormat format_flags,
    bool debug_mode,
    const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The GPU driver name can be one of the following:</p>
<p>• &quot;vulkan&quot;: [Vulkan](CategoryGPU#vulkan)</p>
<p>• &quot;direct3d12&quot;: [D3D12](CategoryGPU#d3d12)</p>
<p>• &quot;metal&quot;: [Metal](CategoryGPU#metal)</p>
<p>• NULL: let SDL pick the optimal driver</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>format_flags</i></dt> 
<dd>a bitflag indicating which shader formats the app is able to provide.</dd> 
<dt><i>debug_mode</i></dt> 
<dd>enable debug mode properties and validations.</dd> 
<dt><i>name</i></dt> 
<dd>the preferred GPU driver, or NULL to let SDL pick the optimal driver.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a GPU context on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUDeviceWithProperties</b>(3), <b>SDL_GetGPUShaderFormats</b>(3), <b>SDL_GetGPUDeviceDriver</b>(3), <b>SDL_DestroyGPUDevice</b>(3), <b>SDL_GPUSupportsShaderFormats</b>(3)</p>
