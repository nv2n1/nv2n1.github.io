---
title: "SDL_REQUIRES(3)"
name: "sdl_requires"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_requires/"
description: "SDL_REQUIRES – Wrapper around Clang thread safety analysis annotations."
---

<p>SDL_REQUIRES – Wrapper around Clang thread safety analysis annotations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
#define SDL_REQUIRES(x) \
  SDL_THREAD_ANNOTATION_ATTRIBUTE__(requires_capability(x))</code></pre><h2>DESCRIPTION</h2>
<p>Please see https://clang.llvm.org/docs/ThreadSafetyAnalysis.html#mutex-h</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
