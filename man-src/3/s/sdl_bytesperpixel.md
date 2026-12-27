---
title: "SDL_BYTESPERPIXEL(3)"
name: "sdl_bytesperpixel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_bytesperpixel/"
description: "SDL_BYTESPERPIXEL – A macro to determine an SDL_PixelFormat's bytes per pixel."
---

<p>SDL_BYTESPERPIXEL – A macro to determine an <b>SDL_PixelFormat</b>'s bytes per pixel.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_BYTESPERPIXEL(format) \
    (SDL_ISPIXELFORMAT_FOURCC(format) ? \
        ((((format) == SDL_PIXELFORMAT_YUY2) || \
          ((format) == SDL_PIXELFORMAT_UYVY) || \
          ((format) == SDL_PIXELFORMAT_YVYU) || \
          ((format) == SDL_PIXELFORMAT_P010)) ? 2 : 1) : (((format) &gt;&gt; 0) &amp; 0xFF))</code></pre><h2>DESCRIPTION</h2>
<p>Note that this macro double-evaluates its parameter, so do not use expressions with side-effects here.</p>
<p>FourCC formats do their best here, but many of them don't have a meaningful measurement of bytes per pixel.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>an <b>SDL_PixelFormat</b> to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the bytes-per-pixel of <b>format</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BITSPERPIXEL</b>(3)</p>
