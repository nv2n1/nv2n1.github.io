---
title: "SDL_PRINTF_FORMAT_STRING(3)"
name: "sdl_printf_format_string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_printf_format_string/"
description: "SDL_PRINTF_FORMAT_STRING – Macro that annotates function params as printf-style format strings."
---

<p>SDL_PRINTF_FORMAT_STRING – Macro that annotates function params as printf-style format strings.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_PRINTF_FORMAT_STRING _Printf_format_string_</code></pre><h2>DESCRIPTION</h2>
<p>If we were to annotate <b>fprintf</b>:</p>

<dl> 
 
<dd> <pre>int fprintf(FILE *f, SDL_PRINTF_FORMAT_STRING const char *fmt, ...);
    </pre> </dd>
</dl>
<p>This notes that <b>fmt</b> should be a printf-style format string. The compiler or other analysis tools can warn when this doesn't appear to be the case.</p>
<p>On compilers without this annotation mechanism, this is defined to nothing.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
