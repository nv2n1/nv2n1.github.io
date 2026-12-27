---
title: "SDL_strcmp(3)"
name: "sdl_strcmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strcmp/"
description: "SDL_strcmp – Compare two null-terminated UTF-8 strings."
---

<p>SDL_strcmp – Compare two null-terminated UTF-8 strings.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_strcmp(const char *str1, const char *str2);</code></pre><h2>DESCRIPTION</h2>
<p>Due to the nature of UTF-8 encoding, this will work with Unicode strings, since effectively this function just compares bytes until it hits a null-terminating character. Also due to the nature of UTF-8, this can be used with <b>SDL_qsort</b>() to put strings in (roughly) alphabetical order.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str1</i></dt> 
<dd>the first string to compare. NULL is not permitted!</dd> 
<dt><i>str2</i></dt> 
<dd>the second string to compare. NULL is not permitted!</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns less than zero if str1 is &quot;less than&quot; str2, greater than zero if str1 is &quot;greater than&quot; str2, and zero if the strings match exactly.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
