---
title: "SDL_DEFINE_COLORSPACE(3)"
name: "sdl_define_colorspace"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_define_colorspace/"
description: "SDL_DEFINE_COLORSPACE – A macro for defining custom SDL_Colorspace formats."
---

<p>SDL_DEFINE_COLORSPACE – A macro for defining custom <b>SDL_Colorspace</b> formats.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_DEFINE_COLORSPACE(type, range, primaries, transfer, matrix, chroma) \
    (((Uint32)(type) &lt;&lt; 28) | ((Uint32)(range) &lt;&lt; 24) | ((Uint32)(chroma) &lt;&lt; 20) | \
    ((Uint32)(primaries) &lt;&lt; 10) | ((Uint32)(transfer) &lt;&lt; 5) | ((Uint32)(matrix) &lt;&lt; 0))</code></pre><h2>DESCRIPTION</h2>
<p>For example, defining <b>SDL_COLORSPACE_SRGB</b> looks like this:</p>

<dl> 
 
<dd> <pre>SDL_DEFINE_COLORSPACE(SDL_COLOR_TYPE_RGB,
                      SDL_COLOR_RANGE_FULL,
                      SDL_COLOR_PRIMARIES_BT709,
                      SDL_TRANSFER_CHARACTERISTICS_SRGB,
                      SDL_MATRIX_COEFFICIENTS_IDENTITY,
                      SDL_CHROMA_LOCATION_NONE)
    </pre> </dd>
</dl> <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>type</i></dt> 
<dd>the type of the new format, probably an <b>SDL_ColorType</b> value.</dd> 
<dt><i>range</i></dt> 
<dd>the range of the new format, probably a <b>SDL_ColorRange</b> value.</dd> 
<dt><i>primaries</i></dt> 
<dd>the primaries of the new format, probably an <b>SDL_ColorPrimaries</b> value.</dd> 
<dt><i>transfer</i></dt> 
<dd>the transfer characteristics of the new format, probably an <b>SDL_TransferCharacteristics</b> value.</dd> 
<dt><i>matrix</i></dt> 
<dd>the matrix coefficients of the new format, probably an <b>SDL_MatrixCoefficients</b> value.</dd> 
<dt><i>chroma</i></dt> 
<dd>the chroma sample location of the new format, probably an <b>SDL_ChromaLocation</b> value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a format value in the style of <b>SDL_Colorspace</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
