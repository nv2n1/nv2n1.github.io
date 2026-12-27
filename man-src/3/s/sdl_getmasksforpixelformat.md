---
title: "SDL_GetMasksForPixelFormat(3)"
name: "sdl_getmasksforpixelformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getmasksforpixelformat/"
description: "SDL_GetMasksForPixelFormat – Convert one of the enumerated pixel formats to a bpp value and RGBA masks."
---

<p>SDL_GetMasksForPixelFormat – Convert one of the enumerated pixel formats to a bpp value and RGBA masks.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
bool SDL_GetMasksForPixelFormat(SDL_PixelFormat format, int *bpp, Uint32 *Rmask, Uint32 *Gmask, Uint32 *Bmask, Uint32 *Amask);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>one of the <b>SDL_PixelFormat</b> values.</dd> 
<dt><i>bpp</i></dt> 
<dd>a bits per pixel value; usually 15, 16, or 32.</dd> 
<dt><i>Rmask</i></dt> 
<dd>a pointer filled in with the red mask for the format.</dd> 
<dt><i>Gmask</i></dt> 
<dd>a pointer filled in with the green mask for the format.</dd> 
<dt><i>Bmask</i></dt> 
<dd>a pointer filled in with the blue mask for the format.</dd> 
<dt><i>Amask</i></dt> 
<dd>a pointer filled in with the alpha mask for the format.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetPixelFormatForMasks</b>(3)</p>
