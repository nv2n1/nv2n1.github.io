---
title: "SDL_CreateRendererWithProperties(3)"
name: "sdl_createrendererwithproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createrendererwithproperties/"
description: "SDL_CreateRendererWithProperties – Create a 2D rendering context for a window, with the specified properties."
---

<p>SDL_CreateRendererWithProperties – Create a 2D rendering context for a window, with the specified properties.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_Renderer * SDL_CreateRendererWithProperties(SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>These are the supported properties:</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_NAME_STRING</b>: the name of the rendering driver to use, if a specific one is desired</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_WINDOW_POINTER</b>: the window where rendering is displayed, required if this isn't a software renderer using a surface</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_SURFACE_POINTER</b>: the surface where rendering is displayed, if you want a software renderer without a window</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_OUTPUT_COLORSPACE_NUMBER</b>: an <b>SDL_Colorspace</b> value describing the colorspace for output to the display, defaults to <b>SDL_COLORSPACE_SRGB</b>. The direct3d11, direct3d12, and metal renderers support <b>SDL_COLORSPACE_SRGB_LINEAR</b>, which is a linear color space and supports HDR output. If you select <b>SDL_COLORSPACE_SRGB_LINEAR</b>, drawing still uses the sRGB colorspace, but values can go beyond 1.0 and float (linear) format textures can be used for HDR content.</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_PRESENT_VSYNC_NUMBER</b>: non-zero if you want present synchronized with the refresh rate. This property can take any value that is supported by <b>SDL_SetRenderVSync</b>() for the renderer.</p>
<p>With the SDL GPU renderer (since SDL 3.4.0):</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_GPU_DEVICE_POINTER</b>: the device to use with the renderer, optional.</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_GPU_SHADERS_SPIRV_BOOLEAN</b>: the app is able to provide SPIR-V shaders to <b>SDL_GPURenderState</b>, optional.</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_GPU_SHADERS_DXIL_BOOLEAN</b>: the app is able to provide DXIL shaders to <b>SDL_GPURenderState</b>, optional.</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_GPU_SHADERS_MSL_BOOLEAN</b>: the app is able to provide MSL shaders to <b>SDL_GPURenderState</b>, optional.</p>
<p>With the vulkan renderer:</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_VULKAN_INSTANCE_POINTER</b>: the VkInstance to use with the renderer, optional.</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_VULKAN_SURFACE_NUMBER</b>: the VkSurfaceKHR to use with the renderer, optional.</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_VULKAN_PHYSICAL_DEVICE_POINTER</b>: the VkPhysicalDevice to use with the renderer, optional.</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_VULKAN_DEVICE_POINTER</b>: the VkDevice to use with the renderer, optional.</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_VULKAN_GRAPHICS_QUEUE_FAMILY_INDEX_NUMBER</b>: the queue family index used for rendering.</p>
<p>• <b>SDL_PROP_RENDERER_CREATE_VULKAN_PRESENT_QUEUE_FAMILY_INDEX_NUMBER</b>: the queue family index used for presentation.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>props</i></dt> 
<dd>the properties to use.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid rendering context or NULL if there was an error; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateProperties</b>(3), <b>SDL_CreateRenderer</b>(3), <b>SDL_CreateSoftwareRenderer</b>(3), <b>SDL_DestroyRenderer</b>(3), <b>SDL_GetRendererName</b>(3)</p>
