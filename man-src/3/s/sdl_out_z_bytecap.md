---
title: "SDL_OUT_Z_BYTECAP(3)"
name: "sdl_out_z_bytecap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_out_z_bytecap/"
description: "SDL_OUT_Z_BYTECAP – Macro that annotates function params with output buffer string size."
---

<p>SDL_OUT_Z_BYTECAP – Macro that annotates function params with output buffer string size.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_OUT_Z_BYTECAP(x) _Out_z_bytecap_(x)</code></pre><h2>DESCRIPTION</h2>
<p>If we were to annotate <b>strcpy</b>:</p>

<dl> 
 
<dd> <pre>char *strcpy(SDL_OUT_Z_BYTECAP(bufsize) char *dst, const char *src, size_t bufsize);
    </pre> </dd>
</dl>
<p>This notes that <b>dst</b> should have a capacity of <b>bufsize</b> bytes in size, and a zero-terminated string is written to it by the function. The compiler or other analysis tools can warn when this doesn't appear to be the case.</p>
<p>On compilers without this annotation mechanism, this is defined to nothing.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
