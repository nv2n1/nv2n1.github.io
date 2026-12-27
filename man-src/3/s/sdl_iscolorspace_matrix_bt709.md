---
title: "SDL_ISCOLORSPACE_MATRIX_BT709(3)"
name: "sdl_iscolorspace_matrix_bt709"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iscolorspace_matrix_bt709/"
description: "SDL_ISCOLORSPACE_MATRIX_BT709 – A macro to determine if an SDL_Colorspace uses BT709 matrix coefficients."
---

<p>SDL_ISCOLORSPACE_MATRIX_BT709 – A macro to determine if an <b>SDL_Colorspace</b> uses BT709 matrix coefficients.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pixels.h&gt;
#define SDL_ISCOLORSPACE_MATRIX_BT709(cspace)        (SDL_COLORSPACEMATRIX(cspace) == SDL_MATRIX_COEFFICIENTS_BT709)</code></pre><h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>cspace</i></dt> 
<dd>an <b>SDL_Colorspace</b> to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if BT709, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
