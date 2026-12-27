---
title: "SDL_HAS_BUILTIN(3)"
name: "sdl_has_builtin"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_has_builtin/"
description: "SDL_HAS_BUILTIN – Check if the compiler supports a given builtin functionality."
---

<p>SDL_HAS_BUILTIN – Check if the compiler supports a given builtin functionality.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_begin_code.h&gt;
#define SDL_HAS_BUILTIN(x) __has_builtin(x)</code></pre><h2>DESCRIPTION</h2>
<p>This allows preprocessor checks for things that otherwise might fail to compile.</p>
<p>Supported by virtually all clang versions and more-recent GCCs. Use this instead of checking the clang version if possible.</p>
<p>On compilers without has_builtin support, this is defined to 0 (always false).</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
