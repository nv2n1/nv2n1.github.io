---
title: "SDL_isinff(3)"
name: "sdl_isinff"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isinff/"
description: "SDL_isinff – Return whether the value is infinity."
---

<p>SDL_isinff – Return whether the value is infinity.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_isinff(float x);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>floating point value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns non-zero if the value is infinity, 0 otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_isinf</b>(3)</p>
