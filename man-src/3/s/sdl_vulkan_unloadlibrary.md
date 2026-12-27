---
title: "SDL_Vulkan_UnloadLibrary(3)"
name: "sdl_vulkan_unloadlibrary"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_vulkan_unloadlibrary/"
description: "SDL_Vulkan_UnloadLibrary – Unload the Vulkan library previously loaded by SDL_Vulkan_LoadLibrary()."
---

<p>SDL_Vulkan_UnloadLibrary – Unload the Vulkan library previously loaded by <b>SDL_Vulkan_LoadLibrary</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_vulkan.h&gt;
void SDL_Vulkan_UnloadLibrary(void);</code></pre><h2>DESCRIPTION</h2>
<p>SDL keeps a counter of how many times this function has been called, so it is safe to call this function multiple times, so long as it is paired with an equivalent number of calls to <b>SDL_Vulkan_LoadLibrary</b>. The library isn't actually unloaded until there have been an equivalent number of calls to <b>SDL_Vulkan_UnloadLibrary</b>.</p>
<p>Once the library has actually been unloaded, if any Vulkan instances remain, they will likely crash the program. Clean up any existing Vulkan resources, and destroy appropriate windows, renderers and GPU devices before calling this function.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_Vulkan_LoadLibrary</b>(3)</p>
