---
title: "SDL_isgraph(3)"
name: "sdl_isgraph"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isgraph/"
description: "SDL_isgraph – Report if a character is any \"printable\" except space."
---

<p>SDL_isgraph – Report if a character is any &quot;printable&quot; except space.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_isgraph(int x);</code></pre><h2>DESCRIPTION</h2>
<p>Be advised that &quot;printable&quot; has a definition that goes back to text terminals from the dawn of computing, making this a sort of special case function that is not suitable for Unicode (or most any) text management.</p>
<p><b>WARNING</b>: Regardless of system locale, this is equivalent to <b>(SDL_isprint(x)) &amp;&amp; ((x) != ' ')</b>.</p>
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
<p><b>SDL_isprint</b>(3)</p>
