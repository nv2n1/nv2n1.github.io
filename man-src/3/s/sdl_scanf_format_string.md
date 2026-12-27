---
title: "SDL_SCANF_FORMAT_STRING(3)"
name: "sdl_scanf_format_string"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_scanf_format_string/"
description: "SDL_SCANF_FORMAT_STRING – Macro that annotates function params as scanf-style format strings."
---

<p>SDL_SCANF_FORMAT_STRING – Macro that annotates function params as scanf-style format strings.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_SCANF_FORMAT_STRING _Scanf_format_string_impl_</code></pre><h2>DESCRIPTION</h2>
<p>If we were to annotate <b>fscanf</b>:</p>

<dl> 
 
<dd> <pre>int fscanf(FILE *f, SDL_SCANF_FORMAT_STRING const char *fmt, ...);
    </pre> </dd>
</dl>
<p>This notes that <b>fmt</b> should be a scanf-style format string. The compiler or other analysis tools can warn when this doesn't appear to be the case.</p>
<p>On compilers without this annotation mechanism, this is defined to nothing.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
