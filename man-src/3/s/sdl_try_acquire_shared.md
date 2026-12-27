---
title: "SDL_TRY_ACQUIRE_SHARED(3)"
name: "sdl_try_acquire_shared"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_try_acquire_shared/"
description: "SDL_TRY_ACQUIRE_SHARED – Wrapper around Clang thread safety analysis annotations."
---

<p>SDL_TRY_ACQUIRE_SHARED – Wrapper around Clang thread safety analysis annotations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
#define SDL_TRY_ACQUIRE_SHARED(x, y) \
  SDL_THREAD_ANNOTATION_ATTRIBUTE__(try_acquire_shared_capability(x, y))</code></pre><h2>DESCRIPTION</h2>
<p>Please see https://clang.llvm.org/docs/ThreadSafetyAnalysis.html#mutex-h</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
