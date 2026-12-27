---
title: "SDL_snprintf(3)"
name: "sdl_snprintf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_snprintf/"
description: "SDL_snprintf – This works exactly like snprintf() but doesn't require access to a C runtime."
---

<p>SDL_snprintf – This works exactly like snprintf() but doesn't require access to a C runtime.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_snprintf(char *text, size_t maxlen, const char *fmt, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Format a string of up to <b>maxlen</b>-1 bytes, converting each '%' item with values provided through variable arguments.</p>
<p>While some C runtimes differ on how to deal with too-large strings, this function null-terminates the output, by treating the null-terminator as part of the <b>maxlen</b> count. Note that if <b>maxlen</b> is zero, however, no bytes will be written at all.</p>
<p>This function returns the number of _bytes_ (not _characters_) that should be written, excluding the null-terminator character. If this returns a number &gt;= <b>maxlen</b>, it means the output string was truncated. A negative return value means an error occurred.</p>
<p>Referencing the output string's pointer with a format item is undefined behavior.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the buffer to write the string into. Must not be NULL.</dd> 
<dt><i>maxlen</i></dt> 
<dd>the maximum bytes to write, including the null-terminator.</dd> 
<dt><i>fmt</i></dt> 
<dd>a printf-style format string. Must not be NULL.</dd> 
<dt><i>...</i></dt> 
<dd>a list of values to be used with the format string.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes that should be written, not counting the null-terminator char, or a negative value on error.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
