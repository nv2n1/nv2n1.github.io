---
title: "SDL_SetSurfaceColorspace(3)"
name: "sdl_setsurfacecolorspace"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setsurfacecolorspace/"
description: "SDL_SetSurfaceColorspace – Set the colorspace used by a surface."
---

<p>SDL_SetSurfaceColorspace – Set the colorspace used by a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_SetSurfaceColorspace(SDL_Surface *surface, SDL_Colorspace colorspace);</code></pre><h2>DESCRIPTION</h2>
<p>Setting the colorspace doesn't change the pixels, only how they are interpreted in color operations.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to update.</dd> 
<dt><i>colorspace</i></dt> 
<dd>an <b>SDL_Colorspace</b> value describing the surface colorspace.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetSurfaceColorspace</b>(3)</p>
