---
title: "SDL_Vulkan_DestroySurface(3)"
name: "sdl_vulkan_destroysurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_vulkan_destroysurface/"
description: "SDL_Vulkan_DestroySurface – Destroy the Vulkan rendering surface of a window."
---

<p>SDL_Vulkan_DestroySurface – Destroy the Vulkan rendering surface of a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_vulkan.h&gt;
void SDL_Vulkan_DestroySurface(VkInstance instance,
                           VkSurfaceKHR surface,
                           const struct VkAllocationCallbacks *allocator);</code></pre><h2>DESCRIPTION</h2>
<p>This should be called before <b>SDL_DestroyWindow</b>, if <b>SDL_Vulkan_CreateSurface</b> was called after <b>SDL_CreateWindow</b>.</p>
<p>The <b>instance</b> must have been created with extensions returned by <b>SDL_Vulkan_GetInstanceExtensions</b>() enabled and <b>surface</b> must have been created successfully by an <b>SDL_Vulkan_CreateSurface</b>() call.</p>
<p>If <b>allocator</b> is NULL, Vulkan will use the system default allocator. This argument is passed directly to Vulkan and isn't used by SDL itself.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>instance</i></dt> 
<dd>the Vulkan instance handle.</dd> 
<dt><i>surface</i></dt> 
<dd>vkSurfaceKHR handle to destroy.</dd> 
<dt><i>allocator</i></dt> 
<dd>a VkAllocationCallbacks struct, which lets the app set the allocator that destroys the surface. Can be NULL.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_Vulkan_GetInstanceExtensions</b>(3), <b>SDL_Vulkan_CreateSurface</b>(3)</p>
