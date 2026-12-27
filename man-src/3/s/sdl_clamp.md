---
title: "SDL_clamp(3)"
name: "sdl_clamp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_clamp/"
description: "SDL_clamp – Return a value clamped to a range."
---

<p>SDL_clamp – Return a value clamped to a range.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_clamp(x, a, b) (((x) &lt; (a)) ? (a) : (((x) &gt; (b)) ? (b) : (x)))</code></pre><h2>DESCRIPTION</h2>
<p>If <b>x</b> is outside the range a values between <b>a</b> and <b>b</b>, the returned value will be <b>a</b> or <b>b</b> as appropriate. Otherwise, <b>x</b> is returned.</p>
<p>This macro will produce incorrect results if <b>b</b> is less than <b>a</b>.</p>
<p>This is a helper macro that might be more clear than writing out the comparisons directly, and works with any type that can be compared with the <b>&lt;</b> and <b>&gt;</b> operators. However, it double-evaluates all its parameters, so do not use expressions with side-effects here.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>the value to compare.</dd> 
<dt><i>a</i></dt> 
<dd>the low end value.</dd> 
<dt><i>b</i></dt> 
<dd>the high end value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns x, clamped between a and b.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
