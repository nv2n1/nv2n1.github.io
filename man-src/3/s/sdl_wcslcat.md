---
title: "SDL_wcslcat(3)"
name: "sdl_wcslcat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_wcslcat/"
description: "SDL_wcslcat – Concatenate wide strings."
---

<p>SDL_wcslcat – Concatenate wide strings.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
size_t SDL_wcslcat(wchar_t *dst, const wchar_t *src, size_t maxlen);</code></pre><h2>DESCRIPTION</h2>
<p>This function appends up to <b>maxlen</b> - <b>SDL_wcslen</b>(dst) - 1 wide characters from <b>src</b> to the end of the wide string in <b>dst</b>, then appends a null terminator.</p>
<p><b>src</b> and <b>dst</b> must not overlap.</p>
<p>If <b>maxlen</b> - <b>SDL_wcslen</b>(dst) - 1 is less than or equal to 0, then <b>dst</b> is unmodified.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>The destination buffer already containing the first null-terminated wide string. Must not be NULL and must not overlap with <b>src</b>.  </dd> 
<dt><i>src</i></dt> 
<dd>The second null-terminated wide string. Must not be NULL, and must not overlap with <b>dst</b>.  </dd> 
<dt><i>maxlen</i></dt> 
<dd>The length (in wide characters) of the destination buffer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the length (in wide characters, excluding the null terminator) of the string in <b>dst</b> plus the length of <b>src</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_wcslcpy</b>(3)</p>
