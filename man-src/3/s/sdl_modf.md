---
title: "SDL_modf(3)"
name: "sdl_modf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_modf/"
description: "SDL_modf – Split x into integer and fractional parts"
---

<p>SDL_modf – Split <b>x</b> into integer and fractional parts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
double SDL_modf(double x, double *y);</code></pre><h2>DESCRIPTION</h2>
<p>This function operates on double-precision floating point values, use <b>SDL_modff</b> for single-precision floats.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>floating point value.</dd> 
<dt><i>y</i></dt> 
<dd>output pointer to store the integer part of <b>x</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the fractional part of <b>x</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_modff</b>(3), <b>SDL_trunc</b>(3), <b>SDL_fmod</b>(3)</p>
