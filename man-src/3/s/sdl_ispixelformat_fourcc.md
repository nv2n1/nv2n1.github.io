---
title: "SDL_ISPIXELFORMAT_FOURCC(3)"
name: "sdl_ispixelformat_fourcc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_ispixelformat_fourcc/"
description: "SDL_ISPIXELFORMAT_FOURCC – A macro to determine if an SDL_PixelFormat is a \"FourCC\" format."
---

<p>SDL_ISPIXELFORMAT_FOURCC – A macro to determine if an <b>SDL_PixelFormat</b> is a &quot;FourCC&quot; format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_ISPIXELFORMAT_FOURCC(format)  /* The flag is set to 1 because 0x1? is not in the printable ASCII range */ \
    ((format) &amp;&amp; (SDL_PIXELFLAG(format) != 1))</code></pre><h2>DESCRIPTION</h2>
<p>This covers custom and other unusual formats.</p>
<p>Note that this macro double-evaluates its parameter, so do not use expressions with side-effects here.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>an <b>SDL_PixelFormat</b> to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the format has alpha, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
