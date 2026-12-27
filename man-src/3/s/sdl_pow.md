---
title: "SDL_pow(3)"
name: "sdl_pow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pow/"
description: "SDL_pow – Raise x to the power y"
---

<p>SDL_pow – Raise <b>x</b> to the power <b>y</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
double SDL_pow(double x, double y);</code></pre><h2>DESCRIPTION</h2>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b>,</p>
<p><b>-INF &lt;= y &lt;= INF</b></p>
<p>Range: <b>-INF &lt;= z &lt;= INF</b></p>
<p>If <b>y</b> is the base of the natural logarithm (e), consider using <b>SDL_exp</b> instead.</p>
<p>This function operates on double-precision floating point values, use <b>SDL_powf</b> for single-precision floats.</p>
<p>This function may use a different approximation across different versions, platforms and configurations. i.e, it can return a different value given the same input on different machines or operating systems, or if SDL is updated.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>the base.</dd> 
<dt><i>y</i></dt> 
<dd>the exponent.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>x</b> raised to the power <b>y</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_powf</b>(3), <b>SDL_exp</b>(3), <b>SDL_log</b>(3)</p>
