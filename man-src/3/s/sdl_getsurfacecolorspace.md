---
title: "SDL_GetSurfaceColorspace(3)"
name: "sdl_getsurfacecolorspace"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsurfacecolorspace/"
description: "SDL_GetSurfaceColorspace – Get the colorspace used by a surface."
---

<p>SDL_GetSurfaceColorspace – Get the colorspace used by a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_Colorspace SDL_GetSurfaceColorspace(SDL_Surface *surface);</code></pre><h2>DESCRIPTION</h2>
<p>The colorspace defaults to <b>SDL_COLORSPACE_SRGB_LINEAR</b> for floating point formats, <b>SDL_COLORSPACE_HDR10</b> for 10-bit formats, <b>SDL_COLORSPACE_SRGB</b> for other RGB surfaces and <b>SDL_COLORSPACE_BT709_FULL</b> for YUV textures.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the <b>SDL_Surface</b> structure to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the colorspace used by the surface, or <b>SDL_COLORSPACE_UNKNOWN</b> if the surface is NULL.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetSurfaceColorspace</b>(3)</p>
