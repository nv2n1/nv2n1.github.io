---
title: "SDL_SetRenderClipRect(3)"
name: "sdl_setrendercliprect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setrendercliprect/"
description: "SDL_SetRenderClipRect – Set the clip rectangle for rendering on the specified target."
---

<p>SDL_SetRenderClipRect – Set the clip rectangle for rendering on the specified target.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetRenderClipRect(SDL_Renderer *renderer, const SDL_Rect *rect);</code></pre><h2>DESCRIPTION</h2>
<p>Each render target has its own clip rectangle. This function sets the cliprect for the current render target.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>rect</i></dt> 
<dd>an <b>SDL_Rect</b> structure representing the clip area, relative to the viewport, or NULL to disable clipping.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderClipRect</b>(3), <b>SDL_RenderClipEnabled</b>(3)</p>
