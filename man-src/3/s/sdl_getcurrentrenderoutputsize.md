---
title: "SDL_GetCurrentRenderOutputSize(3)"
name: "sdl_getcurrentrenderoutputsize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcurrentrenderoutputsize/"
description: "SDL_GetCurrentRenderOutputSize – Get the current output size in pixels of a rendering context."
---

<p>SDL_GetCurrentRenderOutputSize – Get the current output size in pixels of a rendering context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetCurrentRenderOutputSize(SDL_Renderer *renderer, int *w, int *h);</code></pre><h2>DESCRIPTION</h2>
<p>If a rendering target is active, this will return the size of the rendering target in pixels, otherwise return the value of <b>SDL_GetRenderOutputSize</b>().</p>
<p>Rendering target or not, the output will be adjusted by the current logical presentation state, dictated by <b>SDL_SetRenderLogicalPresentation</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>w</i></dt> 
<dd>a pointer filled in with the current width.</dd> 
<dt><i>h</i></dt> 
<dd>a pointer filled in with the current height.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderOutputSize</b>(3)</p>
