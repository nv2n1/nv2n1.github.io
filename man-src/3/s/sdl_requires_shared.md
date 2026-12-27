---
title: "SDL_REQUIRES_SHARED(3)"
name: "sdl_requires_shared"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_requires_shared/"
description: "SDL_REQUIRES_SHARED – Wrapper around Clang thread safety analysis annotations."
---

<p>SDL_REQUIRES_SHARED – Wrapper around Clang thread safety analysis annotations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
#define SDL_REQUIRES_SHARED(x) \
  SDL_THREAD_ANNOTATION_ATTRIBUTE__(requires_shared_capability(x))</code></pre><h2>DESCRIPTION</h2>
<p>Please see https://clang.llvm.org/docs/ThreadSafetyAnalysis.html#mutex-h</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
