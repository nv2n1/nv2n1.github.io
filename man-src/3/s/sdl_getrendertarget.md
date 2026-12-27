---
title: "SDL_GetRenderTarget(3)"
name: "sdl_getrendertarget"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrendertarget/"
description: "SDL_GetRenderTarget – Get the current render target."
---

<p>SDL_GetRenderTarget – Get the current render target.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
SDL_Texture * SDL_GetRenderTarget(SDL_Renderer *renderer);</code></pre><h2>DESCRIPTION</h2>
<p>The default render target is the window for which the renderer was created, and is reported a NULL here.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the current render target or NULL for the default render target.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetRenderTarget</b>(3)</p>
