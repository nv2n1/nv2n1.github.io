---
title: "SDL_atanf(3)"
name: "sdl_atanf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_atanf/"
description: "SDL_atanf – Compute the arc tangent of x."
---

<p>SDL_atanf – Compute the arc tangent of <b>x</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
float SDL_atanf(float x);</code></pre><h2>DESCRIPTION</h2>
<p>The definition of <b>y = atan(x)</b> is <b>x = tan(y)</b>.</p>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b></p>
<p>Range: <b>-Pi/2 &lt;= y &lt;= Pi/2</b></p>
<p>This function operates on single-precision floating point values, use <b>SDL_atan</b> for dboule-precision floats.</p>
<p>To calculate the arc tangent of y / x, use <b>SDL_atan2f</b>.</p>
<p>This function may use a different approximation across different versions, platforms and configurations. i.e, it can return a different value given the same input on different machines or operating systems, or if SDL is updated.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>floating point value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns arc tangent of of <b>x</b> in radians, or 0 if <b>x = 0</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_atan</b>(3), <b>SDL_atan2f</b>(3), <b>SDL_tanf</b>(3)</p>
