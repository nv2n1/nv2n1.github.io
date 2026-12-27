---
title: "SDL_ConvertSurfaceAndColorspace(3)"
name: "sdl_convertsurfaceandcolorspace"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_convertsurfaceandcolorspace/"
description: "SDL_ConvertSurfaceAndColorspace – Copy an existing surface to a new surface of the specified format and colorspace."
---

<p>SDL_ConvertSurfaceAndColorspace – Copy an existing surface to a new surface of the specified format and colorspace.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
SDL_Surface * SDL_ConvertSurfaceAndColorspace(SDL_Surface *surface, SDL_PixelFormat format, SDL_Palette *palette, SDL_Colorspace colorspace, SDL_PropertiesID props);</code></pre><h2>DESCRIPTION</h2>
<p>This function converts an existing surface to a new format and colorspace and returns the new surface. This will perform any pixel format and colorspace conversion needed.</p>
<p>If the original surface has alternate images, the new surface will have a reference to them as well.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the existing <b>SDL_Surface</b> structure to convert.</dd> 
<dt><i>format</i></dt> 
<dd>the new pixel format.</dd> 
<dt><i>palette</i></dt> 
<dd>an optional palette to use for indexed formats, may be NULL.</dd> 
<dt><i>colorspace</i></dt> 
<dd>the new colorspace.</dd> 
<dt><i>props</i></dt> 
<dd>an <b>SDL_PropertiesID</b> with additional color properties, or 0.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the new <b>SDL_Surface</b> structure that is created or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_convertsurface/">SDL_ConvertSurface</a></b>(3), <b>SDL_DestroySurface</b>(3)</p>
