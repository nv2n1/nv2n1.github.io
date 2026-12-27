---
title: "SDL_PT_GUARDED_BY(3)"
name: "sdl_pt_guarded_by"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pt_guarded_by/"
description: "SDL_PT_GUARDED_BY – Wrapper around Clang thread safety analysis annotations."
---

<p>SDL_PT_GUARDED_BY – Wrapper around Clang thread safety analysis annotations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
#define SDL_PT_GUARDED_BY(x) \
  SDL_THREAD_ANNOTATION_ATTRIBUTE__(pt_guarded_by(x))</code></pre><h2>DESCRIPTION</h2>
<p>Please see https://clang.llvm.org/docs/ThreadSafetyAnalysis.html#mutex-h</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
