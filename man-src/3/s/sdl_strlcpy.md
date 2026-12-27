---
title: "SDL_strlcpy(3)"
name: "sdl_strlcpy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strlcpy/"
description: "SDL_strlcpy – Copy a string."
---

<p>SDL_strlcpy – Copy a string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
size_t SDL_strlcpy(char *dst, const char *src, size_t maxlen);</code></pre><h2>DESCRIPTION</h2>
<p>This function copies up to <b>maxlen</b> - 1 characters from <b>src</b> to <b>dst</b>, then appends a null terminator.</p>
<p>If <b>maxlen</b> is 0, no characters are copied and no null terminator is written.</p>
<p>If you want to copy an UTF-8 string but need to ensure that multi-byte sequences are not truncated, consider using <b>SDL_utf8strlcpy</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>The destination buffer. Must not be NULL, and must not overlap with <b>src</b>.  </dd> 
<dt><i>src</i></dt> 
<dd>The null-terminated string to copy. Must not be NULL, and must not overlap with <b>dst</b>.  </dd> 
<dt><i>maxlen</i></dt> 
<dd>The length (in characters) of the destination buffer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the length (in characters, excluding the null terminator) of <b>src</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_strlcat</b>(3), <b>SDL_utf8strlcpy</b>(3)</p>
