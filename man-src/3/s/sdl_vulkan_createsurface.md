---
title: "SDL_Vulkan_CreateSurface(3)"
name: "sdl_vulkan_createsurface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_vulkan_createsurface/"
description: "SDL_Vulkan_CreateSurface – Create a Vulkan rendering surface for a window."
---

<p>SDL_Vulkan_CreateSurface – Create a Vulkan rendering surface for a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_vulkan.h&gt;
bool SDL_Vulkan_CreateSurface(SDL_Window *window,
                                  VkInstance instance,
                                  const struct VkAllocationCallbacks *allocator,
                                  VkSurfaceKHR *surface);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>window</b> must have been created with the <b>SDL_WINDOW_VULKAN</b> flag and <b>instance</b> must have been created with extensions returned by <b>SDL_Vulkan_GetInstanceExtensions</b>() enabled.</p>
<p>If <b>allocator</b> is NULL, Vulkan will use the system default allocator. This argument is passed directly to Vulkan and isn't used by SDL itself.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to which to attach the Vulkan surface.</dd> 
<dt><i>instance</i></dt> 
<dd>the Vulkan instance handle.</dd> 
<dt><i>allocator</i></dt> 
<dd>a VkAllocationCallbacks struct, which lets the app set the allocator that creates the surface. Can be NULL.</dd> 
<dt><i>surface</i></dt> 
<dd>a pointer to a VkSurfaceKHR handle to output the newly created surface.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_Vulkan_GetInstanceExtensions</b>(3), <b>SDL_Vulkan_DestroySurface</b>(3)</p>
