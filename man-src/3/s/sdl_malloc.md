---
title: "SDL_MALLOC(3)"
name: "sdl_malloc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_malloc/"
description: "SDL_MALLOC – A macro to tag a function as an allocator."
---

<p>SDL_MALLOC – A macro to tag a function as an allocator.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDL_MALLOC __declspec(allocator) __desclspec(restrict)</code></pre><h2>DESCRIPTION</h2>
<p>This is a hint to the compiler that a function is an allocator, like malloc(), with certain rules. A description of how GCC treats this hint is here:</p>
<p>https://gcc.gnu.org/onlinedocs/gcc/Common-Function-Attributes.html#index-malloc-function-attribute</p>
<p>On compilers without allocator tag support, this is defined to nothing.</p>
<p>Most apps don't need to, and should not, use this directly.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
