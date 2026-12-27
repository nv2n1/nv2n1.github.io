---
title: "SDL_strupr(3)"
name: "sdl_strupr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strupr/"
description: "SDL_strupr – Convert a string to uppercase."
---

<p>SDL_strupr – Convert a string to uppercase.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
char * SDL_strupr(char *str);</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: Regardless of system locale, this will only convert ASCII values 'A' through 'Z' to uppercase.</p>
<p>This function operates on a null-terminated string of bytes--even if it is malformed UTF-8!--and converts ASCII characters 'a' through 'z' to their uppercase equivalents in-place, returning the original <b>str</b> pointer.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>the string to convert in-place. Can not be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the <b>str</b> pointer passed into this function.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_strlwr</b>(3)</p>
