---
title: "SDL_GetGPURendererDevice(3)"
name: "sdl_getgpurendererdevice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getgpurendererdevice/"
description: "SDL_GetGPURendererDevice – Return the GPU device used by a renderer."
---

<p>SDL_GetGPURendererDevice – Return the GPU device used by a renderer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_GPUDevice * SDL_GetGPURendererDevice(SDL_Renderer *renderer);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the GPU device used by the renderer, or NULL if the renderer is not a GPU renderer; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
