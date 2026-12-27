---
title: "SDL_COLORSPACETYPE(3)"
name: "sdl_colorspacetype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_colorspacetype/"
description: "SDL_COLORSPACETYPE – A macro to retrieve the type of an SDL_Colorspace."
---

<p>SDL_COLORSPACETYPE – A macro to retrieve the type of an <b>SDL_Colorspace</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_COLORSPACETYPE(cspace)       (SDL_ColorType)(((cspace) &gt;&gt; 28) &amp; 0x0F)</code></pre><h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>cspace</i></dt> 
<dd>an <b>SDL_Colorspace</b> to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_ColorType</b> for <b>cspace</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
