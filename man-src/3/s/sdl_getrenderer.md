---
title: "SDL_GetRenderer(3)"
name: "sdl_getrenderer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrenderer/"
description: "SDL_GetRenderer – Get the renderer associated with a window."
---

<p>SDL_GetRenderer – Get the renderer associated with a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_Renderer * SDL_GetRenderer(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the rendering context on success or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
