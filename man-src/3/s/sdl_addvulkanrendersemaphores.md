---
title: "SDL_AddVulkanRenderSemaphores(3)"
name: "sdl_addvulkanrendersemaphores"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_addvulkanrendersemaphores/"
description: "SDL_AddVulkanRenderSemaphores – Add a set of synchronization semaphores for the current frame."
---

<p>SDL_AddVulkanRenderSemaphores – Add a set of synchronization semaphores for the current frame.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_AddVulkanRenderSemaphores(SDL_Renderer *renderer, Uint32 wait_stage_mask, Sint64 wait_semaphore, Sint64 signal_semaphore);</code></pre><h2>DESCRIPTION</h2>
<p>The Vulkan renderer will wait for <b>wait_semaphore</b> before submitting rendering commands and signal <b>signal_semaphore</b> after rendering commands are complete for this frame.</p>
<p>This should be called each frame that you want semaphore synchronization. The Vulkan renderer may have multiple frames in flight on the GPU, so you should have multiple semaphores that are used for synchronization. Querying <b>SDL_PROP_RENDERER_VULKAN_SWAPCHAIN_IMAGE_COUNT_NUMBER</b> will give you the maximum number of semaphores you'll need.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>wait_stage_mask</i></dt> 
<dd>the VkPipelineStageFlags for the wait.</dd> 
<dt><i>wait_semaphore</i></dt> 
<dd>a VkSempahore to wait on before rendering the current frame, or 0 if not needed.</dd> 
<dt><i>signal_semaphore</i></dt> 
<dd>a VkSempahore that SDL will signal when rendering for the current frame is complete, or 0 if not needed.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is <b>NOT</b> safe to call this function from two threads at once.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
