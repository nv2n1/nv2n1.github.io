---
title: "SDL_sqrtf(3)"
name: "sdl_sqrtf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_sqrtf/"
description: "SDL_sqrtf – Compute the square root of x."
---

<p>SDL_sqrtf – Compute the square root of <b>x</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
float SDL_sqrtf(float x);</code></pre><h2>DESCRIPTION</h2>
<p>Domain: <b>0 &lt;= x &lt;= INF</b></p>
<p>Range: <b>0 &lt;= y &lt;= INF</b></p>
<p>This function operates on single-precision floating point values, use <b>SDL_sqrt</b> for double-precision floats.</p>
<p>This function may use a different approximation across different versions, platforms and configurations. i.e, it can return a different value given the same input on different machines or operating systems, or if SDL is updated.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>floating point value. Must be greater than or equal to 0.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns square root of <b>x</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_sqrt</b>(3)</p>
