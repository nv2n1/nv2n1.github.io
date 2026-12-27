---
title: "SDL_wcslcpy(3)"
name: "sdl_wcslcpy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_wcslcpy/"
description: "SDL_wcslcpy – Copy a wide string."
---

<p>SDL_wcslcpy – Copy a wide string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
size_t SDL_wcslcpy(wchar_t *dst, const wchar_t *src, size_t maxlen);</code></pre><h2>DESCRIPTION</h2>
<p>This function copies <b>maxlen</b> - 1 wide characters from <b>src</b> to <b>dst</b>, then appends a null terminator.</p>
<p><b>src</b> and <b>dst</b> must not overlap.</p>
<p>If <b>maxlen</b> is 0, no wide characters are copied and no null terminator is written.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>The destination buffer. Must not be NULL, and must not overlap with <b>src</b>.  </dd> 
<dt><i>src</i></dt> 
<dd>The null-terminated wide string to copy. Must not be NULL, and must not overlap with <b>dst</b>.  </dd> 
<dt><i>maxlen</i></dt> 
<dd>The length (in wide characters) of the destination buffer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the length (in wide characters, excluding the null terminator) of <b>src</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_wcslcat</b>(3)</p>
