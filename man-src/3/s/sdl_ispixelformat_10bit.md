---
title: "SDL_ISPIXELFORMAT_10BIT(3)"
name: "sdl_ispixelformat_10bit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_ispixelformat_10bit/"
description: "SDL_ISPIXELFORMAT_10BIT – A macro to determine if an SDL_PixelFormat is a 10-bit format."
---

<p>SDL_ISPIXELFORMAT_10BIT – A macro to determine if an <b>SDL_PixelFormat</b> is a 10-bit format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_ISPIXELFORMAT_10BIT(format)    \
      (!SDL_ISPIXELFORMAT_FOURCC(format) &amp;&amp; \
       ((SDL_PIXELTYPE(format) == SDL_PIXELTYPE_PACKED32) &amp;&amp; \
        (SDL_PIXELLAYOUT(format) == SDL_PACKEDLAYOUT_2101010)))</code></pre><h2>DESCRIPTION</h2>
<p>Note that this macro double-evaluates its parameter, so do not use expressions with side-effects here.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>an <b>SDL_PixelFormat</b> to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the format is 10-bit, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
