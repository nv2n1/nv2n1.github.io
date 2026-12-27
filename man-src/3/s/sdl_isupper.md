---
title: "SDL_isupper(3)"
name: "sdl_isupper"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isupper/"
description: "SDL_isupper – Report if a character is upper case."
---

<p>SDL_isupper – Report if a character is upper case.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_isupper(int x);</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: Regardless of system locale, this will only treat ASCII values 'A' through 'Z' as true.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>x</i></dt> 
<dd>character value to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns non-zero if x falls within the character class, zero otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
