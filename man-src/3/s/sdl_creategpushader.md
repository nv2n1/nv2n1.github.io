---
title: "SDL_CreateGPUShader(3)"
name: "sdl_creategpushader"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_creategpushader/"
description: "SDL_CreateGPUShader – Creates a shader to be used when creating a graphics pipeline."
---

<p>SDL_CreateGPUShader – Creates a shader to be used when creating a graphics pipeline.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUShader * SDL_CreateGPUShader(
    SDL_GPUDevice *device,
    const SDL_GPUShaderCreateInfo *createinfo);</code></pre><h2>DESCRIPTION</h2>
<p>Shader resource bindings must be authored to follow a particular order depending on the shader format.</p>
<p>For SPIR-V shaders, use the following resource sets:</p>
<p>For vertex shaders:</p>
<p>• 0: Sampled textures, followed by storage textures, followed by storage buffers</p>
<p>• 1: Uniform buffers</p>
<p>For fragment shaders:</p>
<p>• 2: Sampled textures, followed by storage textures, followed by storage buffers</p>
<p>• 3: Uniform buffers</p>
<p>For DXBC and DXIL shaders, use the following register order:</p>
<p>For vertex shaders:</p>
<p>• (t[n], space0): Sampled textures, followed by storage textures, followed by storage buffers</p>
<p>• (s[n], space0): Samplers with indices corresponding to the sampled textures</p>
<p>• (b[n], space1): Uniform buffers</p>
<p>For pixel shaders:</p>
<p>• (t[n], space2): Sampled textures, followed by storage textures, followed by storage buffers</p>
<p>• (s[n], space2): Samplers with indices corresponding to the sampled textures</p>
<p>• (b[n], space3): Uniform buffers</p>
<p>For MSL/metallib, use the following order:</p>
<p>• [[texture]]: Sampled textures, followed by storage textures</p>
<p>• [[sampler]]: Samplers with indices corresponding to the sampled textures</p>
<p>• [[buffer]]: Uniform buffers, followed by storage buffers. Vertex buffer 0 is bound at [[buffer(14)]], vertex buffer 1 at [[buffer(15)]], and so on. Rather than manually authoring vertex buffer indices, use the [[stage_in]] attribute which will automatically use the vertex input information from the <b>SDL_GPUGraphicsPipeline</b>.</p>
<p>Shader semantics other than system-value semantics do not matter in D3D12 and for ease of use the SDL implementation assumes that non system-value semantics will all be TEXCOORD. If you are using HLSL as the shader source language, your vertex semantics should start at TEXCOORD0 and increment like so: TEXCOORD1, TEXCOORD2, etc. If you wish to change the semantic prefix to something other than TEXCOORD you can use <b>SDL_PROP_GPU_DEVICE_CREATE_D3D12_SEMANTIC_NAME_STRING</b> with <b>SDL_CreateGPUDeviceWithProperties</b>().</p>
<p>There are optional properties that can be provided through <b>props</b>. These are the supported properties:</p>
<p>• <b>SDL_PROP_GPU_SHADER_CREATE_NAME_STRING</b>: a name that can be displayed in debugging tools.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>a GPU Context.</dd> 
<dt><i>createinfo</i></dt> 
<dd>a struct describing the state of the shader to create.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a shader object on success, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateGPUGraphicsPipeline</b>(3), <b>SDL_ReleaseGPUShader</b>(3)</p>
