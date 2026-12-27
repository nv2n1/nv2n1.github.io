---
title: "SDL_expf(3)"
name: "sdl_expf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_expf/"
description: "SDL_expf – Compute the exponential of x."
---

<p>SDL_expf – Compute the exponential of <b>x</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
float SDL_expf(float x);</code></pre><h2>DESCRIPTION</h2>
<p>The definition of <b>y = exp(x)</b> is <b>y = e^x</b>, where <b>e</b> is the base of the natural logarithm. The inverse is the natural logarithm, <b>SDL_logf</b>.</p>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b></p>
<p>Range: <b>0 &lt;= y &lt;= INF</b></p>
<p>The output will overflow if <b>exp(x)</b> is too large to be represented.</p>
<p>This function operates on single-precision floating point values, use <b>SDL_exp</b> for double-precision floats.</p>
<p>This function may use a different approximation across different versions, platforms and configurations. i.e, it can return a different value given the same input on different machines or operating systems, or if SDL is updated.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>floating point value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns value of <b>e^x</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_exp</b>(3), <b>SDL_logf</b>(3)</p>
