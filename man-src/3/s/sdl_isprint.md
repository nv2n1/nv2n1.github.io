---
title: "SDL_isprint(3)"
name: "sdl_isprint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isprint/"
description: "SDL_isprint – Report if a character is \"printable\"."
---

<p>SDL_isprint – Report if a character is &quot;printable&quot;.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_isprint(int x);</code></pre><h2>DESCRIPTION</h2>
<p>Be advised that &quot;printable&quot; has a definition that goes back to text terminals from the dawn of computing, making this a sort of special case function that is not suitable for Unicode (or most any) text management.</p>
<p><b>WARNING</b>: Regardless of system locale, this will only treat ASCII values ' ' (0x20) through '~' (0x7E) as true.</p>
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
