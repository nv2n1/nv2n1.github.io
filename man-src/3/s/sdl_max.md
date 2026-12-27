---
title: "SDL_max(3)"
name: "sdl_max"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_max/"
description: "SDL_max – Return the greater of two values."
---

<p>SDL_max – Return the greater of two values.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_max(x, y) (((x) &gt; (y)) ? (x) : (y))</code></pre><h2>DESCRIPTION</h2>
<p>This is a helper macro that might be more clear than writing out the comparisons directly, and works with any type that can be compared with the <b>&gt;</b> operator. However, it double-evaluates both its parameters, so do not use expressions with side-effects here.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>the first value to compare.</dd> 
<dt><i>y</i></dt> 
<dd>the second value to compare.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the greater of <b>x</b> and <b>y</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
