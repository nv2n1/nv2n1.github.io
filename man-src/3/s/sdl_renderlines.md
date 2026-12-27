---
title: "SDL_RenderLines(3)"
name: "sdl_renderlines"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderlines/"
description: "SDL_RenderLines – Draw a series of connected lines on the current rendering target at subpixel precision."
---

<p>SDL_RenderLines – Draw a series of connected lines on the current rendering target at subpixel precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderLines(SDL_Renderer *renderer, const SDL_FPoint *points, int count);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer which should draw multiple lines.</dd> 
<dt><i>points</i></dt> 
<dd>the points along the lines.</dd> 
<dt><i>count</i></dt> 
<dd>the number of points, drawing count-1 lines.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderLine</b>(3)</p>
