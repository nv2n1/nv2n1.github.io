---
title: "SDL_MapSurfaceRGBA(3)"
name: "sdl_mapsurfacergba"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mapsurfacergba/"
description: "SDL_MapSurfaceRGBA – Map an RGBA quadruple to a pixel value for a surface."
---

<p>SDL_MapSurfaceRGBA – Map an RGBA quadruple to a pixel value for a surface.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
Uint32 SDL_MapSurfaceRGBA(SDL_Surface *surface, Uint8 r, Uint8 g, Uint8 b, Uint8 a);</code></pre><h2>DESCRIPTION</h2>
<p>This function maps the RGBA color value to the specified pixel format and returns the pixel value best approximating the given RGBA color value for the given pixel format.</p>
<p>If the surface pixel format has no alpha component the alpha value will be ignored (as it will be in formats with a palette).</p>
<p>If the surface has a palette, the index of the closest matching color in the palette will be returned.</p>
<p>If the pixel format bpp (color depth) is less than 32-bpp then the unused upper bits of the return value can safely be ignored (e.g., with a 16-bpp format the return value can be assigned to a <b>Uint16</b>, and similarly a Uint8 for an 8-bpp format).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>surface</i></dt> 
<dd>the surface to use for the pixel format and palette.</dd> 
<dt><i>r</i></dt> 
<dd>the red component of the pixel in the range 0-255.</dd> 
<dt><i>g</i></dt> 
<dd>the green component of the pixel in the range 0-255.</dd> 
<dt><i>b</i></dt> 
<dd>the blue component of the pixel in the range 0-255.</dd> 
<dt><i>a</i></dt> 
<dd>the alpha component of the pixel in the range 0-255.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pixel value.</p>
 <h2>THREAD SAFETY</h2>
<p>This function can be called on different threads with different surfaces.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_MapSurfaceRGB</b>(3)</p>
