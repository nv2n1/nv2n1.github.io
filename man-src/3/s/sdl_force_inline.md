---
title: "SDL_FORCE_INLINE(3)"
name: "sdl_force_inline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_force_inline/"
description: "SDL_FORCE_INLINE – A macro to demand a function be inlined."
---

<p>SDL_FORCE_INLINE – A macro to demand a function be inlined.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDL_FORCE_INLINE __forceinline</code></pre><h2>DESCRIPTION</h2>
<p>This is a command to the compiler to inline a function. SDL uses this macro in its public headers for a handful of simple functions. On compilers without forceinline support, this is defined to <b>static SDL_INLINE</b>, which is often good enough.</p>
<p>This symbol is used in SDL's headers, but apps and other libraries are welcome to use it for their own interfaces as well.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
