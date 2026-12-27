---
title: "SDL_CreateRenderer(3)"
name: "sdl_createrenderer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createrenderer/"
description: "SDL_CreateRenderer – Create a 2D rendering context for a window."
---

<p>SDL_CreateRenderer – Create a 2D rendering context for a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_Renderer * SDL_CreateRenderer(SDL_Window *window, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>If you want a specific renderer, you can specify its name here. A list of available renderers can be obtained by calling <b>SDL_GetRenderDriver</b>() multiple times, with indices from 0 to <b>SDL_GetNumRenderDrivers</b>()-1. If you don't need a specific renderer, specify NULL and SDL will attempt to choose the best option for you, based on what is available on the user's system.</p>
<p>If <b>name</b> is a comma-separated list, SDL will try each name, in the order listed, until one succeeds or all of them fail.</p>
<p>By default the rendering size matches the window size in pixels, but you can call <b>SDL_SetRenderLogicalPresentation</b>() to change the content size and scaling options.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window where rendering is displayed.</dd> 
<dt><i>name</i></dt> 
<dd>the name of the rendering driver to initialize, or NULL to let SDL choose one.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid rendering context or NULL if there was an error; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateRendererWithProperties</b>(3), <b>SDL_CreateSoftwareRenderer</b>(3), <b>SDL_DestroyRenderer</b>(3), <b>SDL_GetNumRenderDrivers</b>(3), <b>SDL_GetRenderDriver</b>(3), <b>SDL_GetRendererName</b>(3)</p>
