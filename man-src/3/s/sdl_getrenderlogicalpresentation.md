---
title: "SDL_GetRenderLogicalPresentation(3)"
name: "sdl_getrenderlogicalpresentation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrenderlogicalpresentation/"
description: "SDL_GetRenderLogicalPresentation – Get device independent resolution and presentation mode for rendering."
---

<p>SDL_GetRenderLogicalPresentation – Get device independent resolution and presentation mode for rendering.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetRenderLogicalPresentation(SDL_Renderer *renderer, int *w, int *h, SDL_RendererLogicalPresentation *mode);</code></pre><h2>DESCRIPTION</h2>
<p>This function gets the width and height of the logical rendering output, or 0 if a logical resolution is not enabled.</p>
<p>Each render target has its own logical presentation state. This function gets the state for the current render target.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>w</i></dt> 
<dd>an int filled with the logical presentation width.</dd> 
<dt><i>h</i></dt> 
<dd>an int filled with the logical presentation height.</dd> 
<dt><i>mode</i></dt> 
<dd>a variable filled with the logical presentation mode being used.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetRenderLogicalPresentation</b>(3)</p>
