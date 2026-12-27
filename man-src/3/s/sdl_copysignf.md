---
title: "SDL_copysignf(3)"
name: "sdl_copysignf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_copysignf/"
description: "SDL_copysignf – Copy the sign of one floating-point value to another."
---

<p>SDL_copysignf – Copy the sign of one floating-point value to another.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
float SDL_copysignf(float x, float y);</code></pre><h2>DESCRIPTION</h2>
<p>The definition of copysign is that <b></b>copysign(x, y) = abs(x) * <b></b>sign(y)<b></b>.</p>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b>,</p>
<p><b></b>-INF &lt;= y &lt;= <b></b>f<b></b></p>
<p>Range: <b>-INF &lt;= z &lt;= INF</b></p>
<p>This function operates on single-precision floating point values, use <b>SDL_copysign</b> for double-precision floats.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>floating point value to use as the magnitude.</dd> 
<dt><i>y</i></dt> 
<dd>floating point value to use as the sign.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the floating point value with the sign of y and the magnitude of x.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_copysign</b>(3), <b>SDL_fabsf</b>(3)</p>
