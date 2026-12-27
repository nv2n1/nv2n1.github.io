---
title: "SDL_strrev(3)"
name: "sdl_strrev"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strrev/"
description: "SDL_strrev – Reverse a string's contents."
---

<p>SDL_strrev – Reverse a string's contents.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
char * SDL_strrev(char *str);</code></pre><h2>DESCRIPTION</h2>
<p>This reverses a null-terminated string in-place. Only the content of the string is reversed; the null-terminator character remains at the end of the reversed string.</p>
<p><b>WARNING</b>: This function reverses the _bytes_ of the string, not the codepoints. If <b>str</b> is a UTF-8 string with Unicode codepoints &gt; 127, this will ruin the string data. You should only use this function on strings that are completely comprised of low ASCII characters.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>the string to reverse.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>str</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
