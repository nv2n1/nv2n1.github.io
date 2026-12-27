---
title: "SDL_SetRenderTarget(3)"
name: "sdl_setrendertarget"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setrendertarget/"
description: "SDL_SetRenderTarget – Set a texture as the current rendering target."
---

<p>SDL_SetRenderTarget – Set a texture as the current rendering target.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetRenderTarget(SDL_Renderer *renderer, SDL_Texture *texture);</code></pre><h2>DESCRIPTION</h2>
<p>The default render target is the window for which the renderer was created. To stop rendering to a texture and render to the window again, call this function with a NULL <b>texture</b>.</p>
<p>Viewport, cliprect, scale, and logical presentation are unique to each render target. Get and set functions for these states apply to the current render target set by this function, and those states persist on each target when the current render target changes.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>texture</i></dt> 
<dd>the targeted texture, which must be created with the <b>SDL_TEXTUREACCESS_TARGET</b> flag, or NULL to render to the window instead of a texture.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderTarget</b>(3)</p>
