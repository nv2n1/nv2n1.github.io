---
title: "SDL_floorf(3)"
name: "sdl_floorf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_floorf/"
description: "SDL_floorf – Compute the floor of x."
---

<p>SDL_floorf – Compute the floor of <b>x</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
float SDL_floorf(float x);</code></pre><h2>DESCRIPTION</h2>
<p>The floor of <b>x</b> is the largest integer <b>y</b> such that <b>y &lt;= x</b>, i.e <b>x</b> rounded down to the nearest integer.</p>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b></p>
<p>Range: <b>-INF &lt;= y &lt;= INF</b>, y integer</p>
<p>This function operates on single-precision floating point values, use <b>SDL_floor</b> for double-precision floats.</p>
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
<p><b>SDL_floor</b>(3), <b>SDL_ceilf</b>(3), <b>SDL_truncf</b>(3), <b>SDL_roundf</b>(3), <b>SDL_lroundf</b>(3)</p>
