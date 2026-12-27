---
title: "SDL_toupper(3)"
name: "sdl_toupper"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_toupper/"
description: "SDL_toupper – Convert low-ASCII English letters to uppercase."
---

<p>SDL_toupper – Convert low-ASCII English letters to uppercase.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_toupper(int x);</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: Regardless of system locale, this will only convert ASCII values 'a' through 'z' to uppercase.</p>
<p>This function returns the uppercase equivalent of <b>x</b>. If a character cannot be converted, or is already uppercase, this function returns <b>x</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>character value to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns capitalized version of x, or x if no conversion available.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
