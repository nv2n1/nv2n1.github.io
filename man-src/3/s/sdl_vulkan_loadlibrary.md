---
title: "SDL_Vulkan_LoadLibrary(3)"
name: "sdl_vulkan_loadlibrary"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_vulkan_loadlibrary/"
description: "SDL_Vulkan_LoadLibrary – Dynamically load the Vulkan loader library."
---

<p>SDL_Vulkan_LoadLibrary – Dynamically load the Vulkan loader library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_vulkan.h&gt;
bool SDL_Vulkan_LoadLibrary(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>This should be called after initializing the video driver, but before creating any Vulkan windows. If no Vulkan loader library is loaded, the default library will be loaded upon creation of the first Vulkan window.</p>
<p>SDL keeps a counter of how many times this function has been successfully called, so it is safe to call this function multiple times, so long as it is eventually paired with an equivalent number of calls to <b>SDL_Vulkan_UnloadLibrary</b>. The <b>path</b> argument is ignored unless there is no library currently loaded, and and the library isn't actually unloaded until there have been an equivalent number of calls to <b>SDL_Vulkan_UnloadLibrary</b>.</p>
<p>It is fairly common for Vulkan applications to link with libvulkan instead of explicitly loading it at run time. This will work with SDL provided the application links to a dynamic library and both it and SDL use the same search path.</p>
<p>If you specify a non-NULL <b>path</b>, an application should retrieve all of the Vulkan functions it uses from the dynamic library using <b>SDL_Vulkan_GetVkGetInstanceProcAddr</b> unless you can guarantee <b>path</b> points to the same vulkan loader library the application linked to.</p>
<p>On Apple devices, if <b>path</b> is NULL, SDL will attempt to find the <b>vkGetInstanceProcAddr</b> address within all the Mach-O images of the current process. This is because it is fairly common for Vulkan applications to link with libvulkan (and historically MoltenVK was provided as a static library). If it is not found, on macOS, SDL will attempt to load <b>vulkan.framework/vulkan</b>,</p>
<p><b>libvulkan.1.dylib</b>,</p>
<p><b>MoltenVK.framework/MoltenVK</b>, and <b>libMoltenVK.dylib</b>, in that order. On iOS, SDL will attempt to load <b>libMoltenVK.dylib</b>. Applications using a dynamic framework or .dylib must ensure it is included in its application bundle.</p>
<p>On non-Apple devices, application linking with a static libvulkan is not supported. Either do not link to the Vulkan loader or link to a dynamic library version.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>path</i></dt> 
<dd>the platform dependent Vulkan loader library name or NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_Vulkan_GetVkGetInstanceProcAddr</b>(3), <b>SDL_Vulkan_UnloadLibrary</b>(3)</p>
