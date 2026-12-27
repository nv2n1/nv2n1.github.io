---
title: "SDL_ALLOC_SIZE(3)"
name: "sdl_alloc_size"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_alloc_size/"
description: "SDL_ALLOC_SIZE – A macro to tag a function as returning a certain allocation."
---

<p>SDL_ALLOC_SIZE – A macro to tag a function as returning a certain allocation.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDL_ALLOC_SIZE(p) __attribute__((alloc_size(p)))</code></pre><h2>DESCRIPTION</h2>
<p>This is a hint to the compiler that a function allocates and returns a specific amount of memory based on one of its arguments. For example, the C runtime's malloc() function could use this macro with an argument of 1 (first argument to malloc is the size of the allocation).</p>
<p>On compilers without alloc_size support, this is defined to nothing.</p>
<p>Most apps don't need to, and should not, use this directly.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
