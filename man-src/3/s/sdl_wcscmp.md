---
title: "SDL_wcscmp(3)"
name: "sdl_wcscmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_wcscmp/"
description: "SDL_wcscmp – Compare two null-terminated wide strings."
---

<p>SDL_wcscmp – Compare two null-terminated wide strings.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_wcscmp(const wchar_t *str1, const wchar_t *str2);</code></pre><h2>DESCRIPTION</h2>
<p>This only compares wchar_t values until it hits a null-terminating character; it does not care if the string is well-formed UTF-16 (or UTF-32, depending on your platform's wchar_t size), or uses valid Unicode values.</p>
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
