---
title: "SDL_isspace(3)"
name: "sdl_isspace"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isspace/"
description: "SDL_isspace – Report if a character is whitespace."
---

<p>SDL_isspace – Report if a character is whitespace.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_isspace(int x);</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: Regardless of system locale, this will only treat the following ASCII values as true:</p>
<p>• space (0x20)</p>
<p>• tab (0x09)</p>
<p>• newline (0x0A)</p>
<p>• vertical tab (0x0B)</p>
<p>• form feed (0x0C)</p>
<p>• return (0x0D)</p>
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
