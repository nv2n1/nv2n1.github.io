---
title: "SDL_truncf(3)"
name: "sdl_truncf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_truncf/"
description: "SDL_truncf – Truncate x to an integer."
---

<p>SDL_truncf – Truncate <b>x</b> to an integer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
float SDL_truncf(float x);</code></pre><h2>DESCRIPTION</h2>
<p>Rounds <b>x</b> to the next closest integer to 0. This is equivalent to removing the fractional part of <b>x</b>, leaving only the integer part.</p>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b></p>
<p>Range: <b>-INF &lt;= y &lt;= INF</b>, y integer</p>
<p>This function operates on single-precision floating point values, use <b>SDL_trunc</b> for double-precision floats.</p>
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
<p><b>SDL_trunc</b>(3), <b>SDL_fmodf</b>(3), <b>SDL_ceilf</b>(3), <b>SDL_floorf</b>(3), <b>SDL_roundf</b>(3), <b>SDL_lroundf</b>(3)</p>
