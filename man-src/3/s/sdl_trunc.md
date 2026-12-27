---
title: "SDL_trunc(3)"
name: "sdl_trunc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_trunc/"
description: "SDL_trunc – Truncate x to an integer."
---

<p>SDL_trunc – Truncate <b>x</b> to an integer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
double SDL_trunc(double x);</code></pre><h2>DESCRIPTION</h2>
<p>Rounds <b>x</b> to the next closest integer to 0. This is equivalent to removing the fractional part of <b>x</b>, leaving only the integer part.</p>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b></p>
<p>Range: <b>-INF &lt;= y &lt;= INF</b>, y integer</p>
<p>This function operates on double-precision floating point values, use <b>SDL_truncf</b> for single-precision floats.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>floating point value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>x</b> truncated to an integer.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_truncf</b>(3), <b>SDL_fmod</b>(3), <b>SDL_ceil</b>(3), <b>SDL_floor</b>(3), <b>SDL_round</b>(3), <b>SDL_lround</b>(3)</p>
