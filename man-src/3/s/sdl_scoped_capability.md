---
title: "SDL_SCOPED_CAPABILITY(3)"
name: "sdl_scoped_capability"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_scoped_capability/"
description: "SDL_SCOPED_CAPABILITY – Wrapper around Clang thread safety analysis annotations."
---

<p>SDL_SCOPED_CAPABILITY – Wrapper around Clang thread safety analysis annotations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
#define SDL_SCOPED_CAPABILITY \
  SDL_THREAD_ANNOTATION_ATTRIBUTE__(scoped_lockable)</code></pre><h2>DESCRIPTION</h2>
<p>Please see https://clang.llvm.org/docs/ThreadSafetyAnalysis.html#mutex-h</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
