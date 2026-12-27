---
title: "SDL_IN_BYTECAP(3)"
name: "sdl_in_bytecap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_in_bytecap/"
description: "SDL_IN_BYTECAP – Macro that annotates function params with input buffer size."
---

<p>SDL_IN_BYTECAP – Macro that annotates function params with input buffer size.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_IN_BYTECAP(x) _In_bytecount_(x)</code></pre><h2>DESCRIPTION</h2>
<p>If we were to annotate <b>memcpy</b>:</p>

<dl> 
 
<dd> <pre>void *memcpy(void *dst, SDL_IN_BYTECAP(len) const void *src, size_t len);
    </pre> </dd>
</dl>
<p>This notes that <b>src</b> should be <b>len</b> bytes in size and is only read by the function. The compiler or other analysis tools can warn when this doesn't appear to be the case.</p>
<p>On compilers without this annotation mechanism, this is defined to nothing.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
