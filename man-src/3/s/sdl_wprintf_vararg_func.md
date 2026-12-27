---
title: "SDL_WPRINTF_VARARG_FUNC(3)"
name: "sdl_wprintf_vararg_func"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_wprintf_vararg_func/"
description: "SDL_WPRINTF_VARARG_FUNC – Macro that annotates a vararg function that operates like wprintf."
---

<p>SDL_WPRINTF_VARARG_FUNC – Macro that annotates a vararg function that operates like wprintf.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_WPRINTF_VARARG_FUNC( fmtargnumber ) /* __attribute__ (( format( __wprintf__, fmtargnumber, fmtargnumber+1 ))) */</code></pre><h2>DESCRIPTION</h2>
<p>If we were to annotate <b>fwprintf</b>:</p>

<dl> 
 
<dd> <pre>int fwprintf(FILE *f, const wchar_t *fmt, ...) SDL_WPRINTF_VARARG_FUNC(2);
    </pre> </dd>
</dl>
<p>This notes that the second parameter should be a wprintf-style format wide string, followed by <b>...</b>. The compiler or other analysis tools can warn when this doesn't appear to be the case.</p>
<p>On compilers without this annotation mechanism, this is defined to nothing.</p>
<p>This can (and should) be used with <b>SDL_PRINTF_FORMAT_STRING</b> as well, which between them will cover at least Visual Studio, GCC, and Clang.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
