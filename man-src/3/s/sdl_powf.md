---
title: "SDL_powf(3)"
name: "sdl_powf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_powf/"
description: "SDL_powf – Raise x to the power y"
---

<p>SDL_powf – Raise <b>x</b> to the power <b>y</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
float SDL_powf(float x, float y);</code></pre><h2>DESCRIPTION</h2>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b>,</p>
<p><b>-INF &lt;= y &lt;= INF</b></p>
<p>Range: <b>-INF &lt;= z &lt;= INF</b></p>
<p>If <b>y</b> is the base of the natural logarithm (e), consider using <b>SDL_exp</b> instead.</p>
<p>This function operates on single-precision floating point values, use <b>SDL_pow</b> for double-precision floats.</p>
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
<p><b>SDL_pow</b>(3), <b>SDL_expf</b>(3), <b>SDL_logf</b>(3)</p>
