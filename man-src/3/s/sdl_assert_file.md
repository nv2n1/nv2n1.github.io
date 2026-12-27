---
title: "SDL_ASSERT_FILE(3)"
name: "sdl_assert_file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_assert_file/"
description: "SDL_ASSERT_FILE – A macro that reports the current file being compiled, for use in assertions."
---

<p>SDL_ASSERT_FILE – A macro that reports the current file being compiled, for use in assertions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_assert.h&gt;
#define SDL_ASSERT_FILE SDL_FILE</code></pre><h2>DESCRIPTION</h2>
<p>This macro is only defined if it isn't already defined, so to override it (perhaps with something that doesn't provide path information at all, so build machine information doesn't leak into public binaries), apps can define this macro before including <b>SDL_assert</b>.h. For example, defining this to <b>&quot;&quot;</b> will make sure no source path information is included in asserts.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.4.0.</p>
