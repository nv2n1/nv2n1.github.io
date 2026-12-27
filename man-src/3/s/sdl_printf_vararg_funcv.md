---
title: "SDL_PRINTF_VARARG_FUNCV(3)"
name: "sdl_printf_vararg_funcv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_printf_vararg_funcv/"
description: "SDL_PRINTF_VARARG_FUNCV – Macro that annotates a va_list function that operates like printf."
---

<p>SDL_PRINTF_VARARG_FUNCV – Macro that annotates a va_list function that operates like printf.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_PRINTF_VARARG_FUNCV( fmtargnumber ) __attribute__(( format( __printf__, fmtargnumber, 0 )))</code></pre><h2>DESCRIPTION</h2>
<p>If we were to annotate <b>vfprintf</b>:</p>

<dl> 
 
<dd> <pre>int vfprintf(FILE *f, const char *fmt, va_list ap) SDL_PRINTF_VARARG_FUNCV(2);
    </pre> </dd>
</dl>
<p>This notes that the second parameter should be a printf-style format string, followed by a va_list. The compiler or other analysis tools can warn when this doesn't appear to be the case.</p>
<p>On compilers without this annotation mechanism, this is defined to nothing.</p>
<p>This can (and should) be used with <b>SDL_PRINTF_FORMAT_STRING</b> as well, which between them will cover at least Visual Studio, GCC, and Clang.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
