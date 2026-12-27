---
title: "SDL_THREAD_ANNOTATION_ATTRIBUTE__(3)"
name: "sdl_thread_annotation_attribute__"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_thread_annotation_attribute__/"
description: "SDL_THREAD_ANNOTATION_ATTRIBUTE__ – Enable thread safety attributes, only with clang."
---

<p>SDL_THREAD_ANNOTATION_ATTRIBUTE__ – Enable thread safety attributes, only with clang.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
#define SDL_THREAD_ANNOTATION_ATTRIBUTE__(x)   __attribute__((x))</code></pre><h2>DESCRIPTION</h2>
<p>The attributes can be safely erased when compiling with other compilers.</p>
<p>To enable analysis, set these environment variables before running cmake:</p>

<dl> 
 
<dd> <pre>export CC=clang
export CFLAGS=&quot;-DSDL_THREAD_SAFETY_ANALYSIS -Wthread-safety&quot;
    </pre> </dd>
</dl>
