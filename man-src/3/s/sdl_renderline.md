---
title: "SDL_RenderLine(3)"
name: "sdl_renderline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderline/"
description: "SDL_RenderLine – Draw a line on the current rendering target at subpixel precision."
---

<p>SDL_RenderLine – Draw a line on the current rendering target at subpixel precision.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderLine(SDL_Renderer *renderer, float x1, float y1, float x2, float y2);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer which should draw a line.</dd> 
<dt><i>x1</i></dt> 
<dd>the x coordinate of the start point.</dd> 
<dt><i>y1</i></dt> 
<dd>the y coordinate of the start point.</dd> 
<dt><i>x2</i></dt> 
<dd>the x coordinate of the end point.</dd> 
<dt><i>y2</i></dt> 
<dd>the y coordinate of the end point.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RenderLines</b>(3)</p>
