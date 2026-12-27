---
title: "SDL_ispunct(3)"
name: "sdl_ispunct"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_ispunct/"
description: "SDL_ispunct – Report if a character is a punctuation mark."
---

<p>SDL_ispunct – Report if a character is a punctuation mark.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_ispunct(int x);</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: Regardless of system locale, this is equivalent to <b>((SDL_isgraph(x)) &amp;&amp; (!SDL_isalnum(x)))</b>.</p>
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
 <h2>SEE ALSO</h2>
<p><b>SDL_isgraph</b>(3), <b>SDL_isalnum</b>(3)</p>
