---
title: "SDL_isalpha(3)"
name: "sdl_isalpha"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isalpha/"
description: "SDL_isalpha – Query if a character is alphabetic (a letter)."
---

<p>SDL_isalpha – Query if a character is alphabetic (a letter).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_isalpha(int x);</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: Regardless of system locale, this will only treat ASCII values for English 'a-z' and 'A-Z' as true.</p>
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
