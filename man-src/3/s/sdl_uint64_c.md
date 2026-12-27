---
title: "SDL_UINT64_C(3)"
name: "sdl_uint64_c"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_uint64_c/"
description: "SDL_UINT64_C – Append the 64 bit integer suffix to an unsigned integer literal."
---

<p>SDL_UINT64_C – Append the 64 bit integer suffix to an unsigned integer literal.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_UINT64_C(c)  c ## ULL /* or whatever the current compiler uses. */</code></pre><h2>DESCRIPTION</h2>
<p>This helps compilers that might believe a integer literal larger than 0xFFFFFFFF is overflowing a 32-bit value. Use <b>SDL_UINT64_C(0xFFFFFFFF1)</b> instead of <b>0xFFFFFFFF1</b> by itself.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SINT64_C</b>(3)</p>
