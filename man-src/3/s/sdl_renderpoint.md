---
title: "SDL_RenderPoint(3)"
name: "sdl_renderpoint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderpoint/"
description: "SDL_RenderPoint – Draw a point on the current rendering target at subpixel precision."
---

<p>SDL_RenderPoint – Draw a point on the current rendering target at subpixel precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderPoint(SDL_Renderer *renderer, float x, float y);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer which should draw a point.</dd> 
<dt><i>x</i></dt> 
<dd>the x coordinate of the point.</dd> 
<dt><i>y</i></dt> 
<dd>the y coordinate of the point.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderPoints</b>(3)</p>
