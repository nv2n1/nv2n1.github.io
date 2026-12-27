---
title: "SDL_utf8strnlen(3)"
name: "sdl_utf8strnlen"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_utf8strnlen/"
description: "SDL_utf8strnlen – Count the number of codepoints in a UTF-8 string, up to n bytes."
---

<p>SDL_utf8strnlen – Count the number of codepoints in a UTF-8 string, up to n bytes.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
size_t SDL_utf8strnlen(const char *str, size_t bytes);</code></pre><h2>DESCRIPTION</h2>
<p>Counts the _codepoints_, not _bytes_, in <b>str</b>, excluding the null terminator.</p>
<p>If you need to count the bytes in a string instead, consider using <b>SDL_strnlen</b>().</p>
<p>The counting stops at <b>bytes</b> bytes (not codepoints!). This seems counterintuitive, but makes it easy to express the total size of the string's buffer.</p>
<p>Since this handles Unicode, it expects the strings to be well-formed UTF-8 and not a null-terminated string of arbitrary bytes. Bytes that are not valid UTF-8 are treated as Unicode character U+FFFD (REPLACEMENT CHARACTER), so a malformed or incomplete UTF-8 sequence might increase the count by several replacement characters.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>str</i></dt> 
<dd>The null-terminated UTF-8 string to read. Must not be NULL.</dd> 
<dt><i>bytes</i></dt> 
<dd>The maximum amount of bytes to count.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns The length (in codepoints, excluding the null terminator) of <b>src</b> but never more than <b>maxlen</b>.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_utf8strlen</b>(3), <b>SDL_strnlen</b>(3)</p>
