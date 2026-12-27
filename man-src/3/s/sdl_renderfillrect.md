---
title: "SDL_RenderFillRect(3)"
name: "sdl_renderfillrect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderfillrect/"
description: "SDL_RenderFillRect – Fill a rectangle on the current rendering target with the drawing color at subpixel precision."
---

<p>SDL_RenderFillRect – Fill a rectangle on the current rendering target with the drawing color at subpixel precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderFillRect(SDL_Renderer *renderer, const SDL_FRect *rect);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer which should fill a rectangle.</dd> 
<dt><i>rect</i></dt> 
<dd>a pointer to the destination rectangle, or NULL for the entire rendering target.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderFillRects</b>(3)</p>
