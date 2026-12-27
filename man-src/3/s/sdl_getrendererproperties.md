---
title: "SDL_GetRendererProperties(3)"
name: "sdl_getrendererproperties"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrendererproperties/"
description: "SDL_GetRendererProperties – Get the properties associated with a renderer."
---

<p>SDL_GetRendererProperties – Get the properties associated with a renderer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_PropertiesID SDL_GetRendererProperties(SDL_Renderer *renderer);</code></pre><h2>DESCRIPTION</h2>
<p>The following read-only properties are provided by SDL:</p>
<p>• <b>SDL_PROP_RENDERER_NAME_STRING</b>: the name of the rendering driver</p>
<p>• <b>SDL_PROP_RENDERER_WINDOW_POINTER</b>: the window where rendering is displayed, if any</p>
<p>• <b>SDL_PROP_RENDERER_SURFACE_POINTER</b>: the surface where rendering is displayed, if this is a software renderer without a window</p>
<p>• <b>SDL_PROP_RENDERER_VSYNC_NUMBER</b>: the current vsync setting</p>
<p>• <b>SDL_PROP_RENDERER_MAX_TEXTURE_SIZE_NUMBER</b>: the maximum texture width and height</p>
<p>• <b>SDL_PROP_RENDERER_TEXTURE_FORMATS_POINTER</b>: a (const <b>SDL_PixelFormat</b> *) array of pixel formats, terminated with <b>SDL_PIXELFORMAT_UNKNOWN</b>, representing the available texture formats for this renderer.</p>
<p>• <b>SDL_PROP_RENDERER_TEXTURE_WRAPPING_BOOLEAN</b>: true if the renderer supports <b>SDL_TEXTURE_ADDRESS_WRAP</b> on non-power-of-two textures.</p>
<p>• <b>SDL_PROP_RENDERER_OUTPUT_COLORSPACE_NUMBER</b>: an <b>SDL_Colorspace</b> value describing the colorspace for output to the display, defaults to <b>SDL_COLORSPACE_SRGB</b>.</p>
<p>• <b>SDL_PROP_RENDERER_HDR_ENABLED_BOOLEAN</b>: true if the output colorspace is <b>SDL_COLORSPACE_SRGB_LINEAR</b> and the renderer is showing on a display with HDR enabled. This property can change dynamically when <b>SDL_EVENT_WINDOW_HDR_STATE_CHANGED</b> is sent.</p>
<p>• <b>SDL_PROP_RENDERER_SDR_WHITE_POINT_FLOAT</b>: the value of SDR white in the <b>SDL_COLORSPACE_SRGB_LINEAR</b> colorspace. When HDR is enabled, this value is automatically multiplied into the color scale. This property can change dynamically when <b>SDL_EVENT_WINDOW_HDR_STATE_CHANGED</b> is sent.</p>
<p>• <b>SDL_PROP_RENDERER_HDR_HEADROOM_FLOAT</b>: the additional high dynamic range that can be displayed, in terms of the SDR white point. When HDR is not enabled, this will be 1.0. This property can change dynamically when <b>SDL_EVENT_WINDOW_HDR_STATE_CHANGED</b> is sent.</p>
<p>With the direct3d renderer:</p>
<p>• <b>SDL_PROP_RENDERER_D3D9_DEVICE_POINTER</b>: the IDirect3DDevice9 associated with the renderer</p>
<p>With the direct3d11 renderer:</p>
<p>• <b>SDL_PROP_RENDERER_D3D11_DEVICE_POINTER</b>: the ID3D11Device associated with the renderer</p>
<p>• <b>SDL_PROP_RENDERER_D3D11_SWAPCHAIN_POINTER</b>: the IDXGISwapChain1 associated with the renderer. This may change when the window is resized.</p>
<p>With the direct3d12 renderer:</p>
<p>• <b>SDL_PROP_RENDERER_D3D12_DEVICE_POINTER</b>: the ID3D12Device associated with the renderer</p>
<p>• <b>SDL_PROP_RENDERER_D3D12_SWAPCHAIN_POINTER</b>: the IDXGISwapChain4 associated with the renderer.</p>
<p>• <b>SDL_PROP_RENDERER_D3D12_COMMAND_QUEUE_POINTER</b>: the ID3D12CommandQueue associated with the renderer</p>
<p>With the vulkan renderer:</p>
<p>• <b>SDL_PROP_RENDERER_VULKAN_INSTANCE_POINTER</b>: the VkInstance associated with the renderer</p>
<p>• <b>SDL_PROP_RENDERER_VULKAN_SURFACE_NUMBER</b>: the VkSurfaceKHR associated with the renderer</p>
<p>• <b>SDL_PROP_RENDERER_VULKAN_PHYSICAL_DEVICE_POINTER</b>: the VkPhysicalDevice associated with the renderer</p>
<p>• <b>SDL_PROP_RENDERER_VULKAN_DEVICE_POINTER</b>: the VkDevice associated with the renderer</p>
<p>• <b>SDL_PROP_RENDERER_VULKAN_GRAPHICS_QUEUE_FAMILY_INDEX_NUMBER</b>: the queue family index used for rendering</p>
<p>• <b>SDL_PROP_RENDERER_VULKAN_PRESENT_QUEUE_FAMILY_INDEX_NUMBER</b>: the queue family index used for presentation</p>
<p>• <b>SDL_PROP_RENDERER_VULKAN_SWAPCHAIN_IMAGE_COUNT_NUMBER</b>: the number of swapchain images, or potential frames in flight, used by the Vulkan renderer</p>
<p>With the gpu renderer:</p>
<p>• <b>SDL_PROP_RENDERER_GPU_DEVICE_POINTER</b>: the <b>SDL_GPUDevice</b> associated with the renderer</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
