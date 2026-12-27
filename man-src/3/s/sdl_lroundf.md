---
title: "SDL_lroundf(3)"
name: "sdl_lroundf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_lroundf/"
description: "SDL_lroundf – Round x to the nearest integer representable as a long"
---

<p>SDL_lroundf – Round <b>x</b> to the nearest integer representable as a long</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
long SDL_lroundf(float x);</code></pre><h2>DESCRIPTION</h2>
<p>Rounds <b>x</b> to the nearest integer. Values halfway between integers will be rounded away from zero.</p>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b></p>
<p>Range: <b>MIN_LONG &lt;= y &lt;= MAX_LONG</b></p>
<p>This function operates on single-precision floating point values, use <b>SDL_lround</b> for double-precision floats. To get the result as a floating-point type, use <b>SDL_roundf</b>.</p>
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
<p><b>SDL_lround</b>(3), <b>SDL_roundf</b>(3), <b>SDL_floorf</b>(3), <b>SDL_ceilf</b>(3), <b>SDL_truncf</b>(3)</p>
