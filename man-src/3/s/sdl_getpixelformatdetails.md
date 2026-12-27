---
title: "SDL_GetPixelFormatDetails(3)"
name: "sdl_getpixelformatdetails"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getpixelformatdetails/"
description: "SDL_GetPixelFormatDetails – Create an SDL_PixelFormatDetails structure corresponding to a pixel format."
---

<p>SDL_GetPixelFormatDetails – Create an <b>SDL_PixelFormatDetails</b> structure corresponding to a pixel format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
const SDL_PixelFormatDetails * SDL_GetPixelFormatDetails(SDL_PixelFormat format);</code></pre><h2>DESCRIPTION</h2>
<p>Returned structure may come from a shared global cache (i.e. not newly allocated), and hence should not be modified, especially the palette. Weird errors such as <b>Blit combination not supported</b> may occur.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>one of the <b>SDL_PixelFormat</b> values.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>*) Returns a pointer to a <b>SDL_PixelFormatDetails</b> structure or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
