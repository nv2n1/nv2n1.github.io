---
title: "SDL_floor(3)"
name: "sdl_floor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_floor/"
description: "SDL_floor – Compute the floor of x."
---

<p>SDL_floor – Compute the floor of <b>x</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
double SDL_floor(double x);</code></pre><h2>DESCRIPTION</h2>
<p>The floor of <b>x</b> is the largest integer <b>y</b> such that <b>y &lt;= x</b>, i.e <b>x</b> rounded down to the nearest integer.</p>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b></p>
<p>Range: <b>-INF &lt;= y &lt;= INF</b>, y integer</p>
<p>This function operates on double-precision floating point values, use <b>SDL_floorf</b> for single-precision floats.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>floating point value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the floor of <b>x</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_floorf</b>(3), <b>SDL_ceil</b>(3), <b>SDL_trunc</b>(3), <b>SDL_round</b>(3), <b>SDL_lround</b>(3)</p>
