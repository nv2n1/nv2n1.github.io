---
title: "SDL_GetRenderMetalLayer(3)"
name: "sdl_getrendermetallayer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrendermetallayer/"
description: "SDL_GetRenderMetalLayer – Get the CAMetalLayer associated with the given Metal renderer."
---

<p>SDL_GetRenderMetalLayer – Get the CAMetalLayer associated with the given Metal renderer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
void * SDL_GetRenderMetalLayer(SDL_Renderer *renderer);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns <b>void *</b>, so SDL doesn't have to include Metal's headers, but it can be safely cast to a <b>CAMetalLayer *</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the renderer to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a <b>CAMetalLayer *</b> on success, or NULL if the renderer isn't a Metal renderer.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderMetalCommandEncoder</b>(3)</p>
