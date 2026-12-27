---
title: "SDL_INOUT_Z_CAP(3)"
name: "sdl_inout_z_cap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_inout_z_cap/"
description: "SDL_INOUT_Z_CAP – Macro that annotates function params with input/output string buffer size."
---

<p>SDL_INOUT_Z_CAP – Macro that annotates function params with input/output string buffer size.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_INOUT_Z_CAP(x) _Inout_z_cap_(x)</code></pre><h2>DESCRIPTION</h2>
<p>If we were to annotate <b>strlcat</b>:</p>

<dl> 
 
<dd> <pre>size_t strlcat(SDL_INOUT_Z_CAP(maxlen) char *dst, const char *src, size_t maxlen);
    </pre> </dd>
</dl>
<p>This notes that <b>dst</b> is a null-terminated C string, should be <b>maxlen</b> bytes in size, and is both read from and written to by the function. The compiler or other analysis tools can warn when this doesn't appear to be the case.</p>
<p>On compilers without this annotation mechanism, this is defined to nothing.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
