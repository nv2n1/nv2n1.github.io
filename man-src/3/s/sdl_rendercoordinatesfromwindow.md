---
title: "SDL_RenderCoordinatesFromWindow(3)"
name: "sdl_rendercoordinatesfromwindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_rendercoordinatesfromwindow/"
description: "SDL_RenderCoordinatesFromWindow – Get a point in render coordinates when given a point in window coordinates."
---

<p>SDL_RenderCoordinatesFromWindow – Get a point in render coordinates when given a point in window coordinates.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderCoordinatesFromWindow(SDL_Renderer *renderer, float window_x, float window_y, float *x, float *y);</code></pre><h2>DESCRIPTION</h2>
<p>This takes into account several states:</p>
<p>• The window dimensions.</p>
<p>• The logical presentation settings <b></b>(<b>SDL_SetRenderLogicalPresentation</b>)</p>
<p>• The scale <b></b>(<b>SDL_SetRenderScale</b>)</p>
<p>• The viewport <b></b>(<b>SDL_SetRenderViewport</b>)</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>window_x</i></dt> 
<dd>the x coordinate in window coordinates.</dd> 
<dt><i>window_y</i></dt> 
<dd>the y coordinate in window coordinates.</dd> 
<dt><i>x</i></dt> 
<dd>a pointer filled with the x coordinate in render coordinates.</dd> 
<dt><i>y</i></dt> 
<dd>a pointer filled with the y coordinate in render coordinates.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetRenderLogicalPresentation</b>(3), <b>SDL_SetRenderScale</b>(3)</p>
