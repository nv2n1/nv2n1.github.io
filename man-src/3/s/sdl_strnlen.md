---
title: "SDL_strnlen(3)"
name: "sdl_strnlen"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strnlen/"
description: "SDL_strnlen – This works exactly like strnlen() but doesn't require access to a C runtime."
---

<p>SDL_strnlen – This works exactly like strnlen() but doesn't require access to a C runtime.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
size_t SDL_strnlen(const char *str, size_t maxlen);</code></pre><h2>DESCRIPTION</h2>
<p>Counts up to a maximum of <b>maxlen</b> bytes in <b>str</b>, excluding the null terminator.</p>
<p>If you need the length of a UTF-8 string, consider using <b>SDL_utf8strnlen</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>The null-terminated string to read. Must not be NULL.</dd> 
<dt><i>maxlen</i></dt> 
<dd>The maximum amount of bytes to count.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the length (in bytes, excluding the null terminator) of <b>src</b> but never more than <b>maxlen</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_strlen</b>(3), <b>SDL_utf8strlen</b>(3), <b>SDL_utf8strnlen</b>(3)</p>
