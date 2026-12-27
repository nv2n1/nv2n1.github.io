---
title: "SDL_arraysize(3)"
name: "sdl_arraysize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_arraysize/"
description: "SDL_arraysize – The number of elements in a static array."
---

<p>SDL_arraysize – The number of elements in a static array.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_arraysize(array) (sizeof(array)/sizeof(array[0]))</code></pre><h2>DESCRIPTION</h2>
<p>This will compile but return incorrect results for a pointer to an array; it has to be an array the compiler knows the size of.</p>
<p>This macro looks like it double-evaluates the argument, but it does so inside of <b>sizeof</b>, so there are no side-effects here, as expressions do not actually run any code in these cases.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
