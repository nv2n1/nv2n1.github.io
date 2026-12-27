---
title: "SDL_Vulkan_GetInstanceExtensions(3)"
name: "sdl_vulkan_getinstanceextensions"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_vulkan_getinstanceextensions/"
description: "SDL_Vulkan_GetInstanceExtensions – Get the Vulkan instance extensions needed for vkCreateInstance."
---

<p>SDL_Vulkan_GetInstanceExtensions – Get the Vulkan instance extensions needed for vkCreateInstance.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_vulkan.h&gt;
char const * const * SDL_Vulkan_GetInstanceExtensions(Uint32 *count);</code></pre><h2>DESCRIPTION</h2>
<p>This should be called after either calling <b>SDL_Vulkan_LoadLibrary</b>() or creating an <b>SDL_Window</b> with the <b>SDL_WINDOW_VULKAN</b> flag.</p>
<p>On return, the variable pointed to by <b>count</b> will be set to the number of elements returned, suitable for using with VkInstanceCreateInfo::enabledExtensionCount, and the returned array can be used with VkInstanceCreateInfo::ppEnabledExtensionNames, for calling Vulkan's vkCreateInstance API.</p>
<p>You should not free the returned array; it is owned by SDL.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of extensions returned.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an array of extension name strings on success, NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_Vulkan_CreateSurface</b>(3)</p>
