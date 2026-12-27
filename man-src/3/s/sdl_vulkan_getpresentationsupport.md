---
title: "SDL_Vulkan_GetPresentationSupport(3)"
name: "sdl_vulkan_getpresentationsupport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_vulkan_getpresentationsupport/"
description: "SDL_Vulkan_GetPresentationSupport – Query support for presentation via a given physical device and queue family."
---

<p>SDL_Vulkan_GetPresentationSupport – Query support for presentation via a given physical device and queue family.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_vulkan.h&gt;
bool SDL_Vulkan_GetPresentationSupport(VkInstance instance,
                                           VkPhysicalDevice physicalDevice,
                                           Uint32 queueFamilyIndex);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>instance</b> must have been created with extensions returned by <b>SDL_Vulkan_GetInstanceExtensions</b>() enabled.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance</i></dt> 
<dd>the Vulkan instance handle.</dd> 
<dt><i>physicalDevice</i></dt> 
<dd>a valid Vulkan physical device handle.</dd> 
<dt><i>queueFamilyIndex</i></dt> 
<dd>a valid queue family index for the given physical device.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if supported, false if unsupported or an error occurred.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_Vulkan_GetInstanceExtensions</b>(3)</p>
