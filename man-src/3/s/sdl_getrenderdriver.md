---
title: "SDL_GetRenderDriver(3)"
name: "sdl_getrenderdriver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrenderdriver/"
description: "SDL_GetRenderDriver – Use this function to get the name of a built in 2D rendering driver."
---

<p>SDL_GetRenderDriver – Use this function to get the name of a built in 2D rendering driver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_render.h&gt;
const char * SDL_GetRenderDriver(int index);</code></pre><h2>DESCRIPTION</h2>
<p>The list of rendering drivers is given in the order that they are normally initialized by default; the drivers that seem more reasonable to choose first (as far as the SDL developers believe) are earlier in the list.</p>
<p>The names of drivers are all simple, low-ASCII identifiers, like &quot;opengl&quot;, &quot;direct3d12&quot; or &quot;metal&quot;. These never have Unicode characters, and are not meant to be proper names.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>index</i></dt> 
<dd>the index of the rendering driver; the value ranges from 0 to <b>SDL_GetNumRenderDrivers</b>() - 1.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the name of the rendering driver at the requested index, or NULL if an invalid index was specified.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetNumRenderDrivers</b>(3)</p>
