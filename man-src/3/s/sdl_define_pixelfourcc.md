---
title: "SDL_DEFINE_PIXELFOURCC(3)"
name: "sdl_define_pixelfourcc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_define_pixelfourcc/"
description: "SDL_DEFINE_PIXELFOURCC – A macro for defining custom FourCC pixel formats."
---

<p>SDL_DEFINE_PIXELFOURCC – A macro for defining custom FourCC pixel formats.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_DEFINE_PIXELFOURCC(A, B, C, D) SDL_FOURCC(A, B, C, D)</code></pre><h2>DESCRIPTION</h2>
<p>For example, defining <b>SDL_PIXELFORMAT_YV12</b> looks like this:</p>

<dl> 
 
<dd> <pre>SDL_DEFINE_PIXELFOURCC('Y', 'V', '1', '2')
    </pre> </dd>
</dl> <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>A</i></dt> 
<dd>the first character of the FourCC code.</dd> 
<dt><i>B</i></dt> 
<dd>the second character of the FourCC code.</dd> 
<dt><i>C</i></dt> 
<dd>the third character of the FourCC code.</dd> 
<dt><i>D</i></dt> 
<dd>the fourth character of the FourCC code.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a format value in the style of <b>SDL_PixelFormat</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
