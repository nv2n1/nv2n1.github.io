---
title: "SDL_BITSPERPIXEL(3)"
name: "sdl_bitsperpixel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_bitsperpixel/"
description: "SDL_BITSPERPIXEL – A macro to determine an SDL_PixelFormat's bits per pixel."
---

<p>SDL_BITSPERPIXEL – A macro to determine an <b>SDL_PixelFormat</b>'s bits per pixel.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_BITSPERPIXEL(format) \
    (SDL_ISPIXELFORMAT_FOURCC(format) ? 0 : (((format) &gt;&gt; 8) &amp; 0xFF))</code></pre><h2>DESCRIPTION</h2>
<p>Note that this macro double-evaluates its parameter, so do not use expressions with side-effects here.</p>
<p>FourCC formats will report zero here, as it rarely makes sense to measure them per-pixel.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>an <b>SDL_PixelFormat</b> to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the bits-per-pixel of <b>format</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BYTESPERPIXEL</b>(3)</p>
