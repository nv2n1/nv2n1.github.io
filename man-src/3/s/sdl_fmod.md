---
title: "SDL_fmod(3)"
name: "sdl_fmod"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_fmod/"
description: "SDL_fmod – Return the floating-point remainder of x / y"
---

<p>SDL_fmod – Return the floating-point remainder of <b>x / y</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
double SDL_fmod(double x, double y);</code></pre><h2>DESCRIPTION</h2>
<p>Divides <b>x</b> by <b>y</b>, and returns the remainder.</p>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b>,</p>
<p><b>-INF &lt;= y &lt;= INF</b>,</p>
<p><b>y != 0</b></p>
<p>Range: <b>-y &lt;= z &lt;= y</b></p>
<p>This function operates on double-precision floating point values, use <b>SDL_fmodf</b> for single-precision floats.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>the numerator.</dd> 
<dt><i>y</i></dt> 
<dd>the denominator. Must not be 0.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the remainder of <b>x / y</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_fmodf</b>(3), <b>SDL_modf</b>(3), <b>SDL_trunc</b>(3), <b>SDL_ceil</b>(3), <b>SDL_floor</b>(3), <b>SDL_round</b>(3), <b>SDL_lround</b>(3)</p>
