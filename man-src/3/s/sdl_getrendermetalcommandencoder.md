---
title: "SDL_GetRenderMetalCommandEncoder(3)"
name: "sdl_getrendermetalcommandencoder"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrendermetalcommandencoder/"
description: "SDL_GetRenderMetalCommandEncoder – Get the Metal command encoder for the current frame."
---

<p>SDL_GetRenderMetalCommandEncoder – Get the Metal command encoder for the current frame.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
void * SDL_GetRenderMetalCommandEncoder(SDL_Renderer *renderer);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns <b>void *</b>, so SDL doesn't have to include Metal's headers, but it can be safely cast to an <b>id&lt;MTLRenderCommandEncoder&gt;</b>.</p>
<p>This will return NULL if Metal refuses to give SDL a drawable to render to, which might happen if the window is hidden/minimized/offscreen. This doesn't apply to command encoders for render targets, just the window's backbuffer. Check your return values!</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns an <b>id&lt;MTLRenderCommandEncoder&gt;</b> on success, or NULL if the renderer isn't a Metal renderer or there was an error.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderMetalLayer</b>(3)</p>
