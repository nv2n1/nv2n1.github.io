---
title: "SDL_DECLSPEC(3)"
name: "sdl_declspec"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_declspec/"
description: "SDL_DECLSPEC – A macro to tag a symbol as a public API."
---

<p>SDL_DECLSPEC – A macro to tag a symbol as a public API.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDL_DECLSPEC __attribute__ ((visibility("default")))</code></pre><h2>DESCRIPTION</h2>
<p>SDL uses this macro for all its public functions. On some targets, it is used to signal to the compiler that this function needs to be exported from a shared library, but it might have other side effects.</p>
<p>This symbol is used in SDL's headers, but apps and other libraries are welcome to use it for their own interfaces as well.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
