---
title: "SDL_CreateGPURenderer(3)"
name: "sdl_creategpurenderer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_creategpurenderer/"
description: "SDL_CreateGPURenderer – Create a 2D GPU rendering context."
---

<p>SDL_CreateGPURenderer – Create a 2D GPU rendering context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_Renderer * SDL_CreateGPURenderer(SDL_GPUDevice *device, SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>The GPU device to use is passed in as a parameter. If this is NULL, then a device will be created normally and can be retrieved using <b>SDL_GetGPURendererDevice</b>().</p>
<p>The window to use is passed in as a parameter. If this is NULL, then this will become an offscreen renderer. In that case, you should call <b>SDL_SetRenderTarget</b>() to setup rendering to a texture, and then call <b>SDL_RenderPresent</b>() normally to complete drawing a frame.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>the GPU device to use with the renderer, or NULL to create a device.</dd> 
<dt><i>window</i></dt> 
<dd>the window where rendering is displayed, or NULL to create an offscreen renderer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid rendering context or NULL if there was an error; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>If this function is called with a valid GPU device, it should be called on the thread that created the device. If this function is called with a valid window, it should be called on the thread that created the window.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateRendererWithProperties</b>(3), <b>SDL_GetGPURendererDevice</b>(3), <b>SDL_CreateGPUShader</b>(3), <b>SDL_CreateGPURenderState</b>(3), <b>SDL_SetGPURenderState</b>(3)</p>
