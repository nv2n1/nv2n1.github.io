---
title: "SDL_GetRenderDrawColor(3)"
name: "sdl_getrenderdrawcolor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrenderdrawcolor/"
description: "SDL_GetRenderDrawColor – Get the color used for drawing operations (Rect, Line and Clear)."
---

<p>SDL_GetRenderDrawColor – Get the color used for drawing operations (Rect, Line and Clear).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetRenderDrawColor(SDL_Renderer *renderer, Uint8 *r, Uint8 *g, Uint8 *b, Uint8 *a);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>r</i></dt> 
<dd>a pointer filled in with the red value used to draw on the rendering target.</dd> 
<dt><i>g</i></dt> 
<dd>a pointer filled in with the green value used to draw on the rendering target.</dd> 
<dt><i>b</i></dt> 
<dd>a pointer filled in with the blue value used to draw on the rendering target.</dd> 
<dt><i>a</i></dt> 
<dd>a pointer filled in with the alpha value used to draw on the rendering target; usually <b>SDL_ALPHA_OPAQUE</b> (255).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderDrawColorFloat</b>(3), <b>SDL_SetRenderDrawColor</b>(3)</p>
