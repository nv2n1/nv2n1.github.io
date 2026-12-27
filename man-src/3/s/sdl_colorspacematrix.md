---
title: "SDL_COLORSPACEMATRIX(3)"
name: "sdl_colorspacematrix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_colorspacematrix/"
description: "SDL_COLORSPACEMATRIX – A macro to retrieve the matrix coefficients of an SDL_Colorspace."
---

<p>SDL_COLORSPACEMATRIX – A macro to retrieve the matrix coefficients of an <b>SDL_Colorspace</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_COLORSPACEMATRIX(cspace)     (SDL_MatrixCoefficients)((cspace) &amp; 0x1F)</code></pre><h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>cspace</i></dt> 
<dd>an <b>SDL_Colorspace</b> to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>SDL_MatrixCoefficients</b> of <b>cspace</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
