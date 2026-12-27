---
title: "SDL_size_mul_check_overflow(3)"
name: "sdl_size_mul_check_overflow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_size_mul_check_overflow/"
description: "SDL_size_mul_check_overflow – Multiply two integers, checking for overflow."
---

<p>SDL_size_mul_check_overflow – Multiply two integers, checking for overflow.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
SDL_FORCE_INLINE bool SDL_size_mul_check_overflow(size_t a, size_t b, size_t *ret);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>a * b</b> would overflow, return false.</p>
<p>Otherwise store <b>a * b</b> via ret and return true.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>a</i></dt> 
<dd>the multiplicand.</dd> 
<dt><i>b</i></dt> 
<dd>the multiplier.</dd> 
<dt><i>ret</i></dt> 
<dd>on non-overflow output, stores the multiplication result, may not be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns false on overflow, true if result is multiplied without overflow.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
