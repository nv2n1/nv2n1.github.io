---
title: "SDL_GetRenderLogicalPresentationRect(3)"
name: "sdl_getrenderlogicalpresentationrect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrenderlogicalpresentationrect/"
description: "SDL_GetRenderLogicalPresentationRect – Get the final presentation rectangle for rendering."
---

<p>SDL_GetRenderLogicalPresentationRect – Get the final presentation rectangle for rendering.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetRenderLogicalPresentationRect(SDL_Renderer *renderer, SDL_FRect *rect);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the calculated rectangle used for logical presentation, based on the presentation mode and output size. If logical presentation is disabled, it will fill the rectangle with the output size, in pixels.</p>
<p>Each render target has its own logical presentation state. This function gets the rectangle for the current render target.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>rect</i></dt> 
<dd>a pointer filled in with the final presentation rectangle, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetRenderLogicalPresentation</b>(3)</p>
