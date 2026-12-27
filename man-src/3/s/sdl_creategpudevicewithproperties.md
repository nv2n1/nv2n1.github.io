---
title: "SDL_CreateGPUDeviceWithProperties(3)"
name: "sdl_creategpudevicewithproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_creategpudevicewithproperties/"
description: "SDL_CreateGPUDeviceWithProperties – Creates a GPU context."
---

<p>SDL_CreateGPUDeviceWithProperties – Creates a GPU context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gpu.h&gt;
SDL_GPUDevice * SDL_CreateGPUDeviceWithProperties(
    SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>These are the supported properties:</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_DEBUGMODE_BOOLEAN</b>: enable debug mode properties and validations, defaults to true.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_PREFERLOWPOWER_BOOLEAN</b>: enable to prefer energy efficiency over maximum GPU performance, defaults to false.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_VERBOSE_BOOLEAN</b>: enable to automatically log useful debug information on device creation, defaults to true.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_NAME_STRING</b>: the name of the GPU driver to use, if a specific one is desired.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_FEATURE_CLIP_DISTANCE_BOOLEAN</b>: Enable Vulkan device feature shaderClipDistance. If disabled, clip distances are not supported in shader code: gl_ClipDistance[] built-ins of GLSL, SV_ClipDistance0/1 semantics of HLSL and [[clip_distance]] attribute of Metal. Disabling optional features allows the application to run on some older Android devices. Defaults to true.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_FEATURE_DEPTH_CLAMPING_BOOLEAN</b>: Enable Vulkan device feature depthClamp. If disabled, there is no depth clamp support and enable_depth_clip in <b>SDL_GPURasterizerState</b> must always be set to true. Disabling optional features allows the application to run on some older Android devices. Defaults to true.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_FEATURE_INDIRECT_DRAW_FIRST_INSTANCE_BOOLEAN</b>: Enable Vulkan device feature drawIndirectFirstInstance. If disabled, the argument first_instance of <b>SDL_GPUIndirectDrawCommand</b> must be set to zero. Disabling optional features allows the application to run on some older Android devices. Defaults to true.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_FEATURE_ANISOTROPY_BOOLEAN</b>: Enable Vulkan device feature samplerAnisotropy. If disabled, enable_anisotropy of <b>SDL_GPUSamplerCreateInfo</b> must be set to false. Disabling optional features allows the application to run on some older Android devices. Defaults to true.</p>
<p>These are the current shader format properties:</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_SHADERS_PRIVATE_BOOLEAN</b>: The app is able to provide shaders for an NDA platform.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_SHADERS_SPIRV_BOOLEAN</b>: The app is able to provide SPIR-V shaders if applicable.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_SHADERS_DXBC_BOOLEAN</b>: The app is able to provide DXBC shaders if applicable</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_SHADERS_DXIL_BOOLEAN</b>: The app is able to provide DXIL shaders if applicable.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_SHADERS_MSL_BOOLEAN</b>: The app is able to provide MSL shaders if applicable.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_SHADERS_METALLIB_BOOLEAN</b>: The app is able to provide Metal shader libraries if applicable.</p>
<p>With the D3D12 backend:</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_D3D12_SEMANTIC_NAME_STRING</b>: the prefix to use for all vertex semantics, default is &quot;TEXCOORD&quot;.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_D3D12_ALLOW_FEWER_RESOURCE_SLOTS_BOOLEAN</b>: By default, Resourcing Binding Tier 2 is required for D3D12 support. However, an application can set this property to true to enable Tier 1 support, if (and only if) the application uses 8 or fewer storage resources across all shader stages. As of writing, this property is useful for targeting Intel Haswell and Broadwell GPUs; other hardware either supports Tier 2 Resource Binding or does not support D3D12 in any capacity. Defaults to false.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_D3D12_AGILITY_SDK_VERSION_NUMBER</b>: Certain feature checks are only possible on Windows 11 by default. By setting this alongside <b>SDL_PROP_GPU_DEVICE_CREATE_D3D12_AGILITY_SDK_PATH_STRING</b> and vendoring D3D12Core.dll from the D3D12 Agility SDK, you can make those feature checks possible on older platforms. The version you provide must match the one given in the DLL.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_D3D12_AGILITY_SDK_PATH_STRING</b>: Certain feature checks are only possible on Windows 11 by default. By setting this alongside <b>SDL_PROP_GPU_DEVICE_CREATE_D3D12_AGILITY_SDK_VERSION_NUMBER</b> and vendoring D3D12Core.dll from the D3D12 Agility SDK, you can make those feature checks possible on older platforms. The path you provide must be relative to the executable path of your app. Be sure not to put the DLL in the same directory as the exe; Microsoft strongly advises against this!</p>
<p>With the Vulkan backend:</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_VULKAN_REQUIRE_HARDWARE_ACCELERATION_BOOLEAN</b>: By default, Vulkan device enumeration includes drivers of all types, including software renderers (for example, the Lavapipe Mesa driver). This can be useful if your application _requires_ <b>SDL_GPU</b>, but if you can provide your own fallback renderer (for example, an OpenGL renderer) this property can be set to true. Defaults to false.</p>
<p>• <b>SDL_PROP_GPU_DEVICE_CREATE_VULKAN_OPTIONS_POINTER</b>: a pointer to an <b>SDL_GPUVulkanOptions</b> structure to be processed during device creation. This allows configuring a variety of Vulkan-specific options such as increasing the API version and opting into extensions aside from the minimal set SDL requires.</p>
<p>With the Metal backend: -</p>
<p><b>SDL_PROP_GPU_DEVICE_CREATE_METAL_ALLOW_MACFAMILY1_BOOLEAN</b>: By default, macOS support requires what Apple calls &quot;MTLGPUFamilyMac2&quot; hardware or newer. However, an application can set this property to true to enable support for &quot;MTLGPUFamilyMac1&quot; hardware, if (and only if) the application does not write to sRGB textures. (For history's sake: MacFamily1 also does not support indirect command buffers, MSAA depth resolve, and stencil resolve/feedback, but these are not exposed features in <b>SDL_GPU</b>.)</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a GPU context on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGPUShaderFormats</b>(3), <b>SDL_GetGPUDeviceDriver</b>(3), <b>SDL_DestroyGPUDevice</b>(3), <b>SDL_GPUSupportsProperties</b>(3)</p>
