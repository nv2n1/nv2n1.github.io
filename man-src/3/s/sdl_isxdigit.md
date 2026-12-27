---
title: "SDL_isxdigit(3)"
name: "sdl_isxdigit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isxdigit/"
description: "SDL_isxdigit – Report if a character is a hexadecimal digit."
---

<p>SDL_isxdigit – Report if a character is a hexadecimal digit.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_isxdigit(int x);</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: Regardless of system locale, this will only treat ASCII values 'A' through 'F', 'a' through 'f', and '0' through '9', as true.</p>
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
