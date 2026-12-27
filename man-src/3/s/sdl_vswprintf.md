---
title: "SDL_vswprintf(3)"
name: "sdl_vswprintf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_vswprintf/"
description: "SDL_vswprintf – This works exactly like vswprintf() but doesn't require access to a C runtime."
---

<p>SDL_vswprintf – This works exactly like vswprintf() but doesn't require access to a C runtime.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_vswprintf(wchar_t *text, size_t maxlen, const wchar_t *fmt, va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p>Functions identically to <b>SDL_swprintf</b>(), except it takes a <b>va_list</b> instead of using <b>...</b> variable arguments.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the buffer to write the string into. Must not be NULL.</dd> 
<dt><i>maxlen</i></dt> 
<dd>the maximum wide characters to write, including the null-terminator.</dd> 
<dt><i>fmt</i></dt> 
<dd>a printf-style format wide string. Must not be NULL.</dd> 
<dt><i>ap</i></dt> 
<dd>a <b>va_list</b> values to be used with the format string.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of wide characters that should be written, not counting the null-terminator char, or a negative value on error.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
