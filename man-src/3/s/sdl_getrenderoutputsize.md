---
title: "SDL_GetRenderOutputSize(3)"
name: "sdl_getrenderoutputsize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrenderoutputsize/"
description: "SDL_GetRenderOutputSize – Get the output size in pixels of a rendering context."
---

<p>SDL_GetRenderOutputSize – Get the output size in pixels of a rendering context.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_GetRenderOutputSize(SDL_Renderer *renderer, int *w, int *h);</code></pre><h2>DESCRIPTION</h2>
<p>This returns the true output size in pixels, ignoring any render targets or logical size and presentation.</p>
<p>For the output size of the current rendering target, with logical size adjustments, use <b>SDL_GetCurrentRenderOutputSize</b>() instead.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd> 
<dt><i>w</i></dt> 
<dd>a pointer filled in with the width in pixels.</dd> 
<dt><i>h</i></dt> 
<dd>a pointer filled in with the height in pixels.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetCurrentRenderOutputSize</b>(3)</p>
