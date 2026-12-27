---
title: "SDL_RESTRICT(3)"
name: "sdl_restrict"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_restrict/"
description: "SDL_RESTRICT – A macro to tag a pointer variable, to help with pointer aliasing."
---

<p>SDL_RESTRICT – A macro to tag a pointer variable, to help with pointer aliasing.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDL_RESTRICT __restrict</code></pre><h2>DESCRIPTION</h2>
<p>A good explanation of the restrict keyword is here:</p>
<p>https://en.wikipedia.org/wiki/Restrict</p>
<p>On compilers without restrict support, this is defined to nothing.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.4.0.</p>
