---
title: "sdl_getrgba(3)"
name: "sdl_getrgba"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getrgba/"
description: "SDL_GetRGBA – Get RGBA values from a pixel in the specified format."
---

<p>SDL_GetRGBA – Get RGBA values from a pixel in the specified format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
void SDL_GetRGBA(Uint32 pixelvalue, const SDL_PixelFormatDetails *format, const SDL_Palette *palette, Uint8 *r, Uint8 *g, Uint8 *b, Uint8 *a);</code></pre><h2>DESCRIPTION</h2>
<p>This function uses the entire 8-bit [0..255] range when converting color components from pixel formats with less than 8-bits per RGB component (e.g., a completely white pixel in 16-bit RGB565 format would return [0xff, 0xff, 0xff] not [0xf8, 0xfc, 0xf8]).</p>
<p>If the surface has no alpha component, the alpha will be returned as 0xff (100% opaque).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>pixelvalue</i></dt> 
<dd>a pixel value.</dd> 
<dt><i>format</i></dt> 
<dd>a pointer to <b>SDL_PixelFormatDetails</b> describing the pixel format.</dd> 
<dt><i>palette</i></dt> 
<dd>an optional palette for indexed formats, may be NULL.</dd> 
<dt><i>r</i></dt> 
<dd>a pointer filled in with the red component, may be NULL.</dd> 
<dt><i>g</i></dt> 
<dd>a pointer filled in with the green component, may be NULL.</dd> 
<dt><i>b</i></dt> 
<dd>a pointer filled in with the blue component, may be NULL.</dd> 
<dt><i>a</i></dt> 
<dd>a pointer filled in with the alpha component, may be NULL.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, as long as the palette is not modified.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetPixelFormatDetails</b>(3), <b><a href="/docs/linux/man/3-sdl_getrgb/">SDL_GetRGB</a></b>(3), <b><a href="/docs/linux/man/3-sdl_maprgb/">SDL_MapRGB</a></b>(3), <b><a href="/docs/linux/man/3-sdl_maprgba/">SDL_MapRGBA</a></b>(3)</p>
