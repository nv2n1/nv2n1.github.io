---
title: "SDL_RenderClipEnabled(3)"
name: "sdl_renderclipenabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderclipenabled/"
description: "SDL_RenderClipEnabled – Get whether clipping is enabled on the given render target."
---

<p>SDL_RenderClipEnabled – Get whether clipping is enabled on the given render target.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
bool SDL_RenderClipEnabled(SDL_Renderer *renderer);</code></pre><h2>DESCRIPTION</h2>
<p>Each render target has its own clip rectangle. This function checks the cliprect for the current render target.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if clipping is enabled or false if not; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetRenderClipRect</b>(3), <b>SDL_SetRenderClipRect</b>(3)</p>
