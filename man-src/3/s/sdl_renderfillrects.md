---
title: "SDL_RenderFillRects(3)"
name: "sdl_renderfillrects"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderfillrects/"
description: "SDL_RenderFillRects – Fill some number of rectangles on the current rendering target with the drawing color at subpixel precision."
---

<p>SDL_RenderFillRects – Fill some number of rectangles on the current rendering target with the drawing color at subpixel precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderFillRects(SDL_Renderer *renderer, const SDL_FRect *rects, int count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer which should fill multiple rectangles.</dd> 
<dt><i>rects</i></dt> 
<dd>a pointer to an array of destination rectangles.</dd> 
<dt><i>count</i></dt> 
<dd>the number of rectangles.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderFillRect</b>(3)</p>
