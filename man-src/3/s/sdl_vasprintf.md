---
title: "SDL_vasprintf(3)"
name: "sdl_vasprintf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_vasprintf/"
description: "SDL_vasprintf – This works exactly like vasprintf() but doesn't require access to a C runtime."
---

<p>SDL_vasprintf – This works exactly like vasprintf() but doesn't require access to a C runtime.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_vasprintf(char **strp, const char *fmt, va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p>Functions identically to <b>SDL_asprintf</b>(), except it takes a <b>va_list</b> instead of using <b>...</b> variable arguments.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>strp</i></dt> 
<dd>on output, is set to the new string. Must not be NULL.</dd> 
<dt><i>fmt</i></dt> 
<dd>a printf-style format string. Must not be NULL.</dd> 
<dt><i>ap</i></dt> 
<dd>a <b>va_list</b> values to be used with the format string.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes in the newly-allocated string, not counting the null-terminator char, or a negative value on error.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
