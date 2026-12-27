---
title: "SDL_utf8strlcpy(3)"
name: "sdl_utf8strlcpy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_utf8strlcpy/"
description: "SDL_utf8strlcpy – Copy an UTF-8 string."
---

<p>SDL_utf8strlcpy – Copy an UTF-8 string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
size_t SDL_utf8strlcpy(char *dst, const char *src, size_t dst_bytes);</code></pre><h2>DESCRIPTION</h2>
<p>This function copies up to <b>dst_bytes</b> - 1 bytes from <b>src</b> to <b>dst</b> while also ensuring that the string written to <b>dst</b> does not end in a truncated multi-byte sequence. Finally, it appends a null terminator.</p>
<p><b>src</b> and <b>dst</b> must not overlap.</p>
<p>Note that unlike <b>SDL_strlcpy</b>(), this function returns the number of bytes written, not the length of <b>src</b>.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>The destination buffer. Must not be NULL, and must not overlap with <b>src</b>.  </dd> 
<dt><i>src</i></dt> 
<dd>The null-terminated UTF-8 string to copy. Must not be NULL, and must not overlap with <b>dst</b>.  </dd> 
<dt><i>dst_bytes</i></dt> 
<dd>The length (in bytes) of the destination buffer. Must not be 0.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes written, excluding the null terminator.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_strlcpy</b>(3)</p>
