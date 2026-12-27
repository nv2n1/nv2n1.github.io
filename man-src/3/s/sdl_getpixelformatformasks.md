---
title: "SDL_GetPixelFormatForMasks(3)"
name: "sdl_getpixelformatformasks"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getpixelformatformasks/"
description: "SDL_GetPixelFormatForMasks – Convert a bpp value and RGBA masks to an enumerated pixel format."
---

<p>SDL_GetPixelFormatForMasks – Convert a bpp value and RGBA masks to an enumerated pixel format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
SDL_PixelFormat SDL_GetPixelFormatForMasks(int bpp, Uint32 Rmask, Uint32 Gmask, Uint32 Bmask, Uint32 Amask);</code></pre><h2>DESCRIPTION</h2>
<p>This will return <b>SDL_PIXELFORMAT_UNKNOWN</b> if the conversion wasn't possible.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>bpp</i></dt> 
<dd>a bits per pixel value; usually 15, 16, or 32.</dd> 
<dt><i>Rmask</i></dt> 
<dd>the red mask for the format.</dd> 
<dt><i>Gmask</i></dt> 
<dd>the green mask for the format.</dd> 
<dt><i>Bmask</i></dt> 
<dd>the blue mask for the format.</dd> 
<dt><i>Amask</i></dt> 
<dd>the alpha mask for the format.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_PixelFormat</b> value corresponding to the format masks, or <b>SDL_PIXELFORMAT_UNKNOWN</b> if there isn't a match.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetMasksForPixelFormat</b>(3)</p>
