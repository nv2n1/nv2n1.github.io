---
title: "SDL_vsnprintf(3)"
name: "sdl_vsnprintf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_vsnprintf/"
description: "SDL_vsnprintf – This works exactly like vsnprintf() but doesn't require access to a C runtime."
---

<p>SDL_vsnprintf – This works exactly like vsnprintf() but doesn't require access to a C runtime.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_vsnprintf(char *text, size_t maxlen, const char *fmt, va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p>Functions identically to <b>SDL_snprintf</b>(), except it takes a <b>va_list</b> instead of using <b>...</b> variable arguments.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the buffer to write the string into. Must not be NULL.</dd> 
<dt><i>maxlen</i></dt> 
<dd>the maximum bytes to write, including the null-terminator.</dd> 
<dt><i>fmt</i></dt> 
<dd>a printf-style format string. Must not be NULL.</dd> 
<dt><i>ap</i></dt> 
<dd>a <b>va_list</b> values to be used with the format string.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes that should be written, not counting the null-terminator char, or a negative value on error.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
