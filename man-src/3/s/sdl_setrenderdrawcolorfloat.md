---
title: "SDL_SetRenderDrawColorFloat(3)"
name: "sdl_setrenderdrawcolorfloat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setrenderdrawcolorfloat/"
description: "SDL_SetRenderDrawColorFloat – Set the color used for drawing operations (Rect, Line and Clear)."
---

<p>SDL_SetRenderDrawColorFloat – Set the color used for drawing operations (Rect, Line and Clear).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_SetRenderDrawColorFloat(SDL_Renderer *renderer, float r, float g, float b, float a);</code></pre><h2>DESCRIPTION</h2>
<p>Set the color for drawing or filling rectangles, lines, and points, and for <b>SDL_RenderClear</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>r</i></dt> 
<dd>the red value used to draw on the rendering target.</dd> 
<dt><i>g</i></dt> 
<dd>the green value used to draw on the rendering target.</dd> 
<dt><i>b</i></dt> 
<dd>the blue value used to draw on the rendering target.</dd> 
<dt><i>a</i></dt> 
<dd>the alpha value used to draw on the rendering target. Use <b>SDL_SetRenderDrawBlendMode</b> to specify how the alpha channel is used.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderDrawColorFloat</b>(3), <b>SDL_SetRenderDrawColor</b>(3)</p>
