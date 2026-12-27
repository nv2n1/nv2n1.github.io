---
title: "SDL_isalnum(3)"
name: "sdl_isalnum"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isalnum/"
description: "SDL_isalnum – Query if a character is alphabetic (a letter) or a number."
---

<p>SDL_isalnum – Query if a character is alphabetic (a letter) or a number.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_isalnum(int x);</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: Regardless of system locale, this will only treat ASCII values for English 'a-z', 'A-Z', and '0-9' as true.</p>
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
