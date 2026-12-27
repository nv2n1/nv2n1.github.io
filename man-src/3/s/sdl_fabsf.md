---
title: "SDL_fabsf(3)"
name: "sdl_fabsf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_fabsf/"
description: "SDL_fabsf – Compute the absolute value of x"
---

<p>SDL_fabsf – Compute the absolute value of <b>x</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
float SDL_fabsf(float x);</code></pre><h2>DESCRIPTION</h2>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b></p>
<p>Range: <b>0 &lt;= y &lt;= INF</b></p>
<p>This function operates on single-precision floating point values, use <b>SDL_fabs</b> for double-precision floats.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>floating point value to use as the magnitude.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the absolute value of <b>x</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_fabs</b>(3)</p>
