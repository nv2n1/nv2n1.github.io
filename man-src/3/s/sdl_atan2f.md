---
title: "SDL_atan2f(3)"
name: "sdl_atan2f"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_atan2f/"
description: "SDL_atan2f – Compute the arc tangent of y / x, using the signs of x and y to adjust the result's quadrant."
---

<p>SDL_atan2f – Compute the arc tangent of <b>y / x</b>, using the signs of x and y to adjust the result's quadrant.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
float SDL_atan2f(float y, float x);</code></pre><h2>DESCRIPTION</h2>
<p>The definition of <b>z = atan2(x, y)</b> is <b>y = x tan(z)</b>, where the quadrant of z is determined based on the signs of x and y.</p>
<p>Domain: <b>-INF &lt;= x &lt;= INF</b>,</p>
<p><b>-INF &lt;= y &lt;= INF</b></p>
<p>Range: <b>-Pi &lt;= y &lt;= Pi</b></p>
<p>This function operates on single-precision floating point values, use <b>SDL_atan2</b> for double-precision floats.</p>
<p>To calculate the arc tangent of a single value, use <b>SDL_atanf</b>.</p>
<p>This function may use a different approximation across different versions, platforms and configurations. i.e, it can return a different value given the same input on different machines or operating systems, or if SDL is updated.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>y</i></dt> 
<dd>floating point value of the numerator (y coordinate).</dd> 
<dt><i>x</i></dt> 
<dd>floating point value of the denominator (x coordinate).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns arc tangent of of <b>y / x</b> in radians, or, if <b>x = 0</b>, either <b>-Pi/2</b>,</p>
<p><b>0</b>, or <b>Pi/2</b>, depending on the value of <b>y</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_atan2</b>(3), <b>SDL_atan</b>(3), <b>SDL_tan</b>(3)</p>
