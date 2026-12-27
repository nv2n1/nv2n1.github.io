---
title: "SDL_ConvertPixels(3)"
name: "sdl_convertpixels"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_convertpixels/"
description: "SDL_ConvertPixels – Copy a block of pixels of one format to another format."
---

<p>SDL_ConvertPixels – Copy a block of pixels of one format to another format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_surface.h&gt;
bool SDL_ConvertPixels(int width, int height, SDL_PixelFormat src_format, const void *src, int src_pitch, SDL_PixelFormat dst_format, void *dst, int dst_pitch);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>width</i></dt> 
<dd>the width of the block to copy, in pixels.</dd> 
<dt><i>height</i></dt> 
<dd>the height of the block to copy, in pixels.</dd> 
<dt><i>src_format</i></dt> 
<dd>an <b>SDL_PixelFormat</b> value of the <b>src</b> pixels format.</dd> 
<dt><i>src</i></dt> 
<dd>a pointer to the source pixels.</dd> 
<dt><i>src_pitch</i></dt> 
<dd>the pitch of the source pixels, in bytes.</dd> 
<dt><i>dst_format</i></dt> 
<dd>an <b>SDL_PixelFormat</b> value of the <b>dst</b> pixels format.</dd> 
<dt><i>dst</i></dt> 
<dd>a pointer to be filled in with new pixel data.</dd> 
<dt><i>dst_pitch</i></dt> 
<dd>the pitch of the destination pixels, in bytes.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>The same destination pixels should not be used from two threads at once. It is safe to use the same source pixels from multiple threads.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ConvertPixelsAndColorspace</b>(3)</p>
