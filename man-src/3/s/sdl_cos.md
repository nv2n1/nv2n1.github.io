---
title: "SDL_cos(3)"
name: "sdl_cos"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_cos/"
description: "SDL_cos – Compute the cosine of x."
---

<p>SDL_cos – Compute the cosine of <b>x</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
double SDL_cos(double x);</code></pre><h2>DESCRIPTION</h2>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b></p>
<p>Range: <b>-1 &lt;= y &lt;= 1</b></p>
<p>This function operates on double-precision floating point values, use <b>SDL_cosf</b> for single-precision floats.</p>
<p>This function may use a different approximation across different versions, platforms and configurations. i.e, it can return a different value given the same input on different machines or operating systems, or if SDL is updated.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>floating point value, in radians.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns cosine of <b>x</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_cosf</b>(3), <b>SDL_acos</b>(3), <b>SDL_sin</b>(3)</p>
