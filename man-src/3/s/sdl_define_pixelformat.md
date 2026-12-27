---
title: "SDL_DEFINE_PIXELFORMAT(3)"
name: "sdl_define_pixelformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_define_pixelformat/"
description: "SDL_DEFINE_PIXELFORMAT – A macro for defining custom non-FourCC pixel formats."
---

<p>SDL_DEFINE_PIXELFORMAT – A macro for defining custom non-FourCC pixel formats.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_DEFINE_PIXELFORMAT(type, order, layout, bits, bytes) \
    ((1 &lt;&lt; 28) | ((type) &lt;&lt; 24) | ((order) &lt;&lt; 20) | ((layout) &lt;&lt; 16) | \
     ((bits) &lt;&lt; 8) | ((bytes) &lt;&lt; 0))</code></pre><h2>DESCRIPTION</h2>
<p>For example, defining <b>SDL_PIXELFORMAT_RGBA8888</b> looks like this:</p>

<dl> 
 
<dd> <pre>SDL_DEFINE_PIXELFORMAT(SDL_PIXELTYPE_PACKED32, SDL_PACKEDORDER_RGBA, SDL_PACKEDLAYOUT_8888, 32, 4)
    </pre> </dd>
</dl> <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>type</i></dt> 
<dd>the type of the new format, probably a <b>SDL_PixelType</b> value.</dd> 
<dt><i>order</i></dt> 
<dd>the order of the new format, probably a <b>SDL_BitmapOrder</b>, <b>SDL_PackedOrder</b>, or <b>SDL_ArrayOrder</b> value.</dd> 
<dt><i>layout</i></dt> 
<dd>the layout of the new format, probably an <b>SDL_PackedLayout</b> value or zero.</dd> 
<dt><i>bits</i></dt> 
<dd>the number of bits per pixel of the new format.</dd> 
<dt><i>bytes</i></dt> 
<dd>the number of bytes per pixel of the new format.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a format value in the style of <b>SDL_PixelFormat</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
