---
title: "SDL_FILE(3)"
name: "sdl_file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_file/"
description: "SDL_FILE – A macro that reports the current file being compiled."
---

<p>SDL_FILE – A macro that reports the current file being compiled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
#define SDL_FILE    __FILE_NAME__</code></pre><h2>DESCRIPTION</h2>
<p>This macro is only defined if it isn't already defined, so to override it (perhaps with something that doesn't provide path information at all, so build machine information doesn't leak into public binaries), apps can define this macro before including SDL.h or <b>SDL_assert</b>.h.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
