---
title: "sdl_maprgba(3)"
name: "sdl_maprgba"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_maprgba/"
description: "SDL_MapRGBA – Map an RGBA quadruple to a pixel value for a given pixel format."
---

<p>SDL_MapRGBA – Map an RGBA quadruple to a pixel value for a given pixel format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
Uint32 SDL_MapRGBA(const SDL_PixelFormatDetails *format, const SDL_Palette *palette, Uint8 r, Uint8 g, Uint8 b, Uint8 a);</code></pre><h2>DESCRIPTION</h2>
<p>This function maps the RGBA color value to the specified pixel format and returns the pixel value best approximating the given RGBA color value for the given pixel format.</p>
<p>If the specified pixel format has no alpha component the alpha value will be ignored (as it will be in formats with a palette).</p>
<p>If the format has a palette (8-bit) the index of the closest matching color in the palette will be returned.</p>
<p>If the pixel format bpp (color depth) is less than 32-bpp then the unused upper bits of the return value can safely be ignored (e.g., with a 16-bpp format the return value can be assigned to a <b>Uint16</b>, and similarly a Uint8 for an 8-bpp format).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>a pointer to <b>SDL_PixelFormatDetails</b> describing the pixel format.</dd> 
<dt><i>palette</i></dt> 
<dd>an optional palette for indexed formats, may be NULL.</dd> 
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
<p>It is safe to call this function from any thread, as long as the palette is not modified.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetPixelFormatDetails</b>(3), <b><a href="/docs/linux/man/3-sdl_getrgba/">SDL_GetRGBA</a></b>(3), <b><a href="/docs/linux/man/3-sdl_maprgb/">SDL_MapRGB</a></b>(3), <b>SDL_MapSurfaceRGBA</b>(3)</p>
