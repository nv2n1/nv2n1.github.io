---
title: "SDL_Vulkan_GetVkGetInstanceProcAddr(3)"
name: "sdl_vulkan_getvkgetinstanceprocaddr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_vulkan_getvkgetinstanceprocaddr/"
description: "SDL_Vulkan_GetVkGetInstanceProcAddr – Get the address of the vkGetInstanceProcAddr function."
---

<p>SDL_Vulkan_GetVkGetInstanceProcAddr – Get the address of the <b>vkGetInstanceProcAddr</b> function.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_vulkan.h&gt;
SDL_FunctionPointer SDL_Vulkan_GetVkGetInstanceProcAddr(void);</code></pre><h2>DESCRIPTION</h2>
<p>This should be called after either calling <b>SDL_Vulkan_LoadLibrary</b>() or creating an <b>SDL_Window</b> with the <b>SDL_WINDOW_VULKAN</b> flag.</p>
<p>The actual type of the returned function pointer is PFN_vkGetInstanceProcAddr, but that isn't available because the Vulkan headers are not included here. You should cast the return value of this function to that type, e.g.</p>
<p><b>vkGetInstanceProcAddr = (PFN_vkGetInstanceProcAddr)SDL_Vulkan_GetVkGetInstanceProcAddr();</b></p>
 <h2>RETURN VALUE</h2>
<p>Returns the function pointer for <b>vkGetInstanceProcAddr</b> or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
