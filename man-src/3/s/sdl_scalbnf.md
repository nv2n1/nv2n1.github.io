---
title: "SDL_scalbnf(3)"
name: "sdl_scalbnf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_scalbnf/"
description: "SDL_scalbnf – Scale x by an integer power of two."
---

<p>SDL_scalbnf – Scale <b>x</b> by an integer power of two.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
float SDL_scalbnf(float x, int n);</code></pre><h2>DESCRIPTION</h2>
<p>Multiplies <b>x</b> by the <b>n</b>th power of the floating point radix (always 2).</p>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b>,</p>
<p><b>n</b> integer</p>
<p>Range: <b>-INF &lt;= y &lt;= INF</b></p>
<p>This function operates on single-precision floating point values, use <b>SDL_scalbn</b> for double-precision floats.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>floating point value to be scaled.</dd> 
<dt><i>n</i></dt> 
<dd>integer exponent.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>x * 2^n</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_scalbn</b>(3), <b>SDL_powf</b>(3)</p>
