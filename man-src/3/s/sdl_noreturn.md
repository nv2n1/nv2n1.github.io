---
title: "SDL_NORETURN(3)"
name: "sdl_noreturn"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_noreturn/"
description: "SDL_NORETURN – A macro to tag a function as never-returning."
---

<p>SDL_NORETURN – A macro to tag a function as never-returning.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDL_NORETURN __attribute__((noreturn))</code></pre><h2>DESCRIPTION</h2>
<p>This is a hint to the compiler that a function does not return. An example of a function like this is the C runtime's exit() function.</p>
<p>This hint can lead to code optimizations, and help analyzers understand code flow better. On compilers without noreturn support, this is defined to nothing.</p>
<p>This symbol is used in SDL's headers, but apps and other libraries are welcome to use it for their own interfaces as well.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
