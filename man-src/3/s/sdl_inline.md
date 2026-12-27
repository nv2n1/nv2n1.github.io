---
title: "SDL_INLINE(3)"
name: "sdl_inline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_inline/"
description: "SDL_INLINE – A macro to request a function be inlined."
---

<p>SDL_INLINE – A macro to request a function be inlined.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDL_INLINE __inline</code></pre><h2>DESCRIPTION</h2>
<p>This is a hint to the compiler to inline a function. The compiler is free to ignore this request. On compilers without inline support, this is defined to nothing.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
