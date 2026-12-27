---
title: "SDL_ISPIXELFORMAT_ALPHA(3)"
name: "sdl_ispixelformat_alpha"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_ispixelformat_alpha/"
description: "SDL_ISPIXELFORMAT_ALPHA – A macro to determine if an SDL_PixelFormat has an alpha channel."
---

<p>SDL_ISPIXELFORMAT_ALPHA – A macro to determine if an <b>SDL_PixelFormat</b> has an alpha channel.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_ISPIXELFORMAT_ALPHA(format)   \
    ((SDL_ISPIXELFORMAT_PACKED(format) &amp;&amp; \
      ((SDL_PIXELORDER(format) == SDL_PACKEDORDER_ARGB) || \
       (SDL_PIXELORDER(format) == SDL_PACKEDORDER_RGBA) || \
       (SDL_PIXELORDER(format) == SDL_PACKEDORDER_ABGR) || \
       (SDL_PIXELORDER(format) == SDL_PACKEDORDER_BGRA))) || \
     (SDL_ISPIXELFORMAT_ARRAY(format) &amp;&amp; \
      ((SDL_PIXELORDER(format) == SDL_ARRAYORDER_ARGB) || \
       (SDL_PIXELORDER(format) == SDL_ARRAYORDER_RGBA) || \
       (SDL_PIXELORDER(format) == SDL_ARRAYORDER_ABGR) || \
       (SDL_PIXELORDER(format) == SDL_ARRAYORDER_BGRA))))</code></pre><h2>DESCRIPTION</h2>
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
