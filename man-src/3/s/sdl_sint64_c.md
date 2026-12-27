---
title: "SDL_SINT64_C(3)"
name: "sdl_sint64_c"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_sint64_c/"
description: "SDL_SINT64_C – Append the 64 bit integer suffix to a signed integer literal."
---

<p>SDL_SINT64_C – Append the 64 bit integer suffix to a signed integer literal.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_SINT64_C(c)  c ## LL  /* or whatever the current compiler uses. */</code></pre><h2>DESCRIPTION</h2>
<p>This helps compilers that might believe a integer literal larger than 0xFFFFFFFF is overflowing a 32-bit value. Use <b>SDL_SINT64_C(0xFFFFFFFF1)</b> instead of <b>0xFFFFFFFF1</b> by itself.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_UINT64_C</b>(3)</p>
