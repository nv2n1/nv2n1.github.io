---
title: "SDL_wcsnlen(3)"
name: "sdl_wcsnlen"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_wcsnlen/"
description: "SDL_wcsnlen – This works exactly like wcsnlen() but doesn't require access to a C runtime."
---

<p>SDL_wcsnlen – This works exactly like wcsnlen() but doesn't require access to a C runtime.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
size_t SDL_wcsnlen(const wchar_t *wstr, size_t maxlen);</code></pre><h2>DESCRIPTION</h2>
<p>Counts up to a maximum of <b>maxlen</b> wchar_t values in <b>wstr</b>, excluding the null terminator.</p>
<p>Like <b>SDL_strnlen</b> only counts bytes and not codepoints in a UTF-8 string, this counts wchar_t values in a string, even if the string's encoding is of variable width, like UTF-16.</p>
<p>Also be aware that wchar_t is different sizes on different platforms (4 bytes on Linux, 2 on Windows, etc).</p>
<p>Also, <b>maxlen</b> is a count of wide characters, not bytes!</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>wstr</i></dt> 
<dd>The null-terminated wide string to read. Must not be NULL.</dd> 
<dt><i>maxlen</i></dt> 
<dd>The maximum amount of wide characters to count.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the length (in wide characters, excluding the null terminator) of <b>wstr</b> but never more than <b>maxlen</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_wcslen</b>(3), <b>SDL_utf8strlen</b>(3), <b>SDL_utf8strnlen</b>(3)</p>
