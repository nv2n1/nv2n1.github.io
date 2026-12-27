---
title: "SDL_min(3)"
name: "sdl_min"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_min/"
description: "SDL_min – Return the lesser of two values."
---

<p>SDL_min – Return the lesser of two values.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_min(x, y) (((x) &lt; (y)) ? (x) : (y))</code></pre><h2>DESCRIPTION</h2>
<p>This is a helper macro that might be more clear than writing out the comparisons directly, and works with any type that can be compared with the <b>&lt;</b> operator. However, it double-evaluates both its parameters, so do not use expressions with side-effects here.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>the first value to compare.</dd> 
<dt><i>y</i></dt> 
<dd>the second value to compare.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the lesser of <b>x</b> and <b>y</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
