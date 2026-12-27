---
title: "SDL_wcsncmp(3)"
name: "sdl_wcsncmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_wcsncmp/"
description: "SDL_wcsncmp – Compare two wide strings up to a number of wchar_t values."
---

<p>SDL_wcsncmp – Compare two wide strings up to a number of wchar_t values.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_wcsncmp(const wchar_t *str1, const wchar_t *str2, size_t maxlen);</code></pre><h2>DESCRIPTION</h2>
<p>This only compares wchar_t values; it does not care if the string is well-formed UTF-16 (or UTF-32, depending on your platform's wchar_t size), or uses valid Unicode values.</p>
<p>Note that while this function is intended to be used with UTF-16 (or UTF-32, depending on your platform's definition of wchar_t), it is comparing raw wchar_t values and not Unicode codepoints: <b>maxlen</b> specifies a wchar_t limit! If the limit lands in the middle of a multi-wchar UTF-16 sequence, it will only compare a portion of the final character.</p>
<p><b>maxlen</b> specifies a maximum number of wchar_t to compare; if the strings match to this number of wide chars (or both have matched to a null-terminator character before this count), they will be considered equal.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str1</i></dt> 
<dd>the first string to compare. NULL is not permitted!</dd> 
<dt><i>str2</i></dt> 
<dd>the second string to compare. NULL is not permitted!</dd> 
<dt><i>maxlen</i></dt> 
<dd>the maximum number of wchar_t to compare.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns less than zero if str1 is &quot;less than&quot; str2, greater than zero if str1 is &quot;greater than&quot; str2, and zero if the strings match exactly.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
