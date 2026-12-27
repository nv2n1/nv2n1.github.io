---
title: "SDL_fmodf(3)"
name: "sdl_fmodf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_fmodf/"
description: "SDL_fmodf – Return the floating-point remainder of x / y"
---

<p>SDL_fmodf – Return the floating-point remainder of <b>x / y</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
float SDL_fmodf(float x, float y);</code></pre><h2>DESCRIPTION</h2>
<p>Divides <b>x</b> by <b>y</b>, and returns the remainder.</p>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b>,</p>
<p><b>-INF &lt;= y &lt;= INF</b>,</p>
<p><b>y != 0</b></p>
<p>Range: <b>-y &lt;= z &lt;= y</b></p>
<p>This function operates on single-precision floating point values, use <b>SDL_fmod</b> for double-precision floats.</p>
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
<p><b>SDL_fmod</b>(3), <b>SDL_truncf</b>(3), <b>SDL_modff</b>(3), <b>SDL_ceilf</b>(3), <b>SDL_floorf</b>(3), <b>SDL_roundf</b>(3), <b>SDL_lroundf</b>(3)</p>
