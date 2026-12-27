---
title: "SDL_PIXELLAYOUT(3)"
name: "sdl_pixellayout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pixellayout/"
description: "SDL_PIXELLAYOUT – A macro to retrieve the layout of an SDL_PixelFormat."
---

<p>SDL_PIXELLAYOUT – A macro to retrieve the layout of an <b>SDL_PixelFormat</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_PIXELLAYOUT(format)  (((format) &gt;&gt; 16) &amp; 0x0F)</code></pre><h2>DESCRIPTION</h2>
<p>This is usually a value from the <b>SDL_PackedLayout</b> enumeration, or zero if a layout doesn't make sense for the format type.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>format</i></dt> 
<dd>an <b>SDL_PixelFormat</b> to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the layout of <b>format</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
