---
title: "SDL_NO_THREAD_SAFETY_ANALYSIS(3)"
name: "sdl_no_thread_safety_analysis"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_no_thread_safety_analysis/"
description: "SDL_NO_THREAD_SAFETY_ANALYSIS – Wrapper around Clang thread safety analysis annotations."
---

<p>SDL_NO_THREAD_SAFETY_ANALYSIS – Wrapper around Clang thread safety analysis annotations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
#define SDL_NO_THREAD_SAFETY_ANALYSIS \
  SDL_THREAD_ANNOTATION_ATTRIBUTE__(no_thread_safety_analysis)</code></pre><h2>DESCRIPTION</h2>
<p>Please see https://clang.llvm.org/docs/ThreadSafetyAnalysis.html#mutex-h</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
