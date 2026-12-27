---
title: "SDL_roundf(3)"
name: "sdl_roundf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_roundf/"
description: "SDL_roundf – Round x to the nearest integer."
---

<p>SDL_roundf – Round <b>x</b> to the nearest integer.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
float SDL_roundf(float x);</code></pre><h2>DESCRIPTION</h2>
<p>Rounds <b>x</b> to the nearest integer. Values halfway between integers will be rounded away from zero.</p>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b></p>
<p>Range: <b>-INF &lt;= y &lt;= INF</b>, y integer</p>
<p>This function operates on single-precision floating point values, use <b>SDL_round</b> for double-precision floats. To get the result as an integer type, use <b>SDL_lroundf</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>floating point value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the nearest integer to <b>x</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_round</b>(3), <b>SDL_lroundf</b>(3), <b>SDL_floorf</b>(3), <b>SDL_ceilf</b>(3), <b>SDL_truncf</b>(3)</p>
