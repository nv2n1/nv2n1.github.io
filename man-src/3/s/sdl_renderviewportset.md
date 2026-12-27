---
title: "SDL_RenderViewportSet(3)"
name: "sdl_renderviewportset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderviewportset/"
description: "SDL_RenderViewportSet – Return whether an explicit rectangle was set as the viewport."
---

<p>SDL_RenderViewportSet – Return whether an explicit rectangle was set as the viewport.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderViewportSet(SDL_Renderer *renderer);</code></pre><h2>DESCRIPTION</h2>
<p>This is useful if you're saving and restoring the viewport and want to know whether you should restore a specific rectangle or NULL.</p>
<p>Each render target has its own viewport. This function checks the viewport for the current render target.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the viewport was set to a specific rectangle, or false if it was set to NULL (the entire target).</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderViewport</b>(3), <b>SDL_SetRenderViewport</b>(3)</p>
