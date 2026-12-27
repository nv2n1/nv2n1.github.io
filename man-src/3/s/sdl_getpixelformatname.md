---
title: "SDL_GetPixelFormatName(3)"
name: "sdl_getpixelformatname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getpixelformatname/"
description: "SDL_GetPixelFormatName – Get the human readable name of a pixel format."
---

<p>SDL_GetPixelFormatName – Get the human readable name of a pixel format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
const char * SDL_GetPixelFormatName(SDL_PixelFormat format);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>the pixel format to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the human readable name of the specified pixel format or <b></b>&quot;<b>SDL_PIXELFORMAT_UNKNOWN</b>&quot; if the format isn't recognized.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
