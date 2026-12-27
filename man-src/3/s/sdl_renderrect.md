---
title: "SDL_RenderRect(3)"
name: "sdl_renderrect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderrect/"
description: "SDL_RenderRect – Draw a rectangle on the current rendering target at subpixel precision."
---

<p>SDL_RenderRect – Draw a rectangle on the current rendering target at subpixel precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderRect(SDL_Renderer *renderer, const SDL_FRect *rect);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer which should draw a rectangle.</dd> 
<dt><i>rect</i></dt> 
<dd>a pointer to the destination rectangle, or NULL to outline the entire rendering target.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderRects</b>(3)</p>
