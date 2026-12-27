---
title: "SDL_GetRendererName(3)"
name: "sdl_getrenderername"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrenderername/"
description: "SDL_GetRendererName – Get the name of a renderer."
---

<p>SDL_GetRendererName – Get the name of a renderer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
const char * SDL_GetRendererName(SDL_Renderer *renderer);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>renderer</i></dt> 
<dd>the rendering context.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of the selected renderer, or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateRenderer</b>(3), <b>SDL_CreateRendererWithProperties</b>(3)</p>
