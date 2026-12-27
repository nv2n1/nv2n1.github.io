---
title: "SDL_iscntrl(3)"
name: "sdl_iscntrl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iscntrl/"
description: "SDL_iscntrl – Report if a character is a control character."
---

<p>SDL_iscntrl – Report if a character is a control character.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_iscntrl(int x);</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: Regardless of system locale, this will only treat ASCII values 0 through 0x1F, and 0x7F, as true.</p>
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
