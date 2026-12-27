---
title: "SDL_OUT_CAP(3)"
name: "sdl_out_cap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_out_cap/"
description: "SDL_OUT_CAP – Macro that annotates function params with output buffer size."
---

<p>SDL_OUT_CAP – Macro that annotates function params with output buffer size.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_OUT_CAP(x) _Out_cap_(x)</code></pre><h2>DESCRIPTION</h2>
<p>If we were to annotate <b>wcsncpy</b>:</p>

<dl> 
 
<dd> <pre>char *wcscpy(SDL_OUT_CAP(bufsize) wchar_t *dst, const wchar_t *src, size_t bufsize);
    </pre> </dd>
</dl>
<p>This notes that <b>dst</b> should have a capacity of <b>bufsize</b> wchar_t in size, and is only written to by the function. The compiler or other analysis tools can warn when this doesn't appear to be the case.</p>
<p>This operates on counts of objects, not bytes. Use <b>SDL_OUT_BYTECAP</b> for bytes.</p>
<p>On compilers without this annotation mechanism, this is defined to nothing.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
