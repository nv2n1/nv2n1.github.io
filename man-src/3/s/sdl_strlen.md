---
title: "SDL_strlen(3)"
name: "sdl_strlen"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_strlen/"
description: "SDL_strlen – This works exactly like strlen() but doesn't require access to a C runtime."
---

<p>SDL_strlen – This works exactly like strlen() but doesn't require access to a C runtime.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
size_t SDL_strlen(const char *str);</code></pre><h2>DESCRIPTION</h2>
<p>Counts the bytes in <b>str</b>, excluding the null terminator.</p>
<p>If you need the length of a UTF-8 string, consider using <b>SDL_utf8strlen</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>The null-terminated string to read. Must not be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the length (in bytes, excluding the null terminator) of <b>src</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_strnlen</b>(3), <b>SDL_utf8strlen</b>(3), <b>SDL_utf8strnlen</b>(3)</p>
