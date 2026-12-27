---
title: "SDL_strncmp(3)"
name: "sdl_strncmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strncmp/"
description: "SDL_strncmp – Compare two UTF-8 strings up to a number of bytes."
---

<p>SDL_strncmp – Compare two UTF-8 strings up to a number of bytes.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_strncmp(const char *str1, const char *str2, size_t maxlen);</code></pre><h2>DESCRIPTION</h2>
<p>Due to the nature of UTF-8 encoding, this will work with Unicode strings, since effectively this function just compares bytes until it hits a null-terminating character. Also due to the nature of UTF-8, this can be used with <b>SDL_qsort</b>() to put strings in (roughly) alphabetical order.</p>
<p>Note that while this function is intended to be used with UTF-8, it is doing a bytewise comparison, and <b>maxlen</b> specifies a _byte_ limit! If the limit lands in the middle of a multi-byte UTF-8 sequence, it will only compare a portion of the final character.</p>
<p><b>maxlen</b> specifies a maximum number of bytes to compare; if the strings match to this number of bytes (or both have matched to a null-terminator character before this number of bytes), they will be considered equal.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str1</i></dt> 
<dd>the first string to compare. NULL is not permitted!</dd> 
<dt><i>str2</i></dt> 
<dd>the second string to compare. NULL is not permitted!</dd> 
<dt><i>maxlen</i></dt> 
<dd>the maximum number of _bytes_ to compare.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns less than zero if str1 is &quot;less than&quot; str2, greater than zero if str1 is &quot;greater than&quot; str2, and zero if the strings match exactly.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
