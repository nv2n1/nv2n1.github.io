---
title: "SDL_utf8strlen(3)"
name: "sdl_utf8strlen"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_utf8strlen/"
description: "SDL_utf8strlen – Count the number of codepoints in a UTF-8 string."
---

<p>SDL_utf8strlen – Count the number of codepoints in a UTF-8 string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
size_t SDL_utf8strlen(const char *str);</code></pre><h2>DESCRIPTION</h2>
<p>Counts the _codepoints_, not _bytes_, in <b>str</b>, excluding the null terminator.</p>
<p>If you need to count the bytes in a string instead, consider using <b>SDL_strlen</b>().</p>
<p>Since this handles Unicode, it expects the strings to be well-formed UTF-8 and not a null-terminated string of arbitrary bytes. Bytes that are not valid UTF-8 are treated as Unicode character U+FFFD (REPLACEMENT CHARACTER), so a malformed or incomplete UTF-8 sequence might increase the count by several replacement characters.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>The null-terminated UTF-8 string to read. Must not be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns The length (in codepoints, excluding the null terminator) of <b>src</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_utf8strnlen</b>(3), <b>SDL_strlen</b>(3)</p>
