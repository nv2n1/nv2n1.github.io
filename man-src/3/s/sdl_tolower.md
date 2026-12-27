---
title: "SDL_tolower(3)"
name: "sdl_tolower"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_tolower/"
description: "SDL_tolower – Convert low-ASCII English letters to lowercase."
---

<p>SDL_tolower – Convert low-ASCII English letters to lowercase.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_tolower(int x);</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: Regardless of system locale, this will only convert ASCII values 'A' through 'Z' to lowercase.</p>
<p>This function returns the lowercase equivalent of <b>x</b>. If a character cannot be converted, or is already lowercase, this function returns <b>x</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>character value to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns lowercase version of x, or x if no conversion available.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
