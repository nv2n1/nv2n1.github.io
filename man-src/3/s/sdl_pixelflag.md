---
title: "SDL_PIXELFLAG(3)"
name: "sdl_pixelflag"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pixelflag/"
description: "SDL_PIXELFLAG – A macro to retrieve the flags of an SDL_PixelFormat."
---

<p>SDL_PIXELFLAG – A macro to retrieve the flags of an <b>SDL_PixelFormat</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_PIXELFLAG(format)    (((format) &gt;&gt; 28) &amp; 0x0F)</code></pre><h2>DESCRIPTION</h2>
<p>This macro is generally not needed directly by an app, which should use specific tests, like <b>SDL_ISPIXELFORMAT_FOURCC</b>, instead.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>an <b>SDL_PixelFormat</b> to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the flags of <b>format</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
