---
title: "SDL_GetCPUCacheLineSize(3)"
name: "sdl_getcpucachelinesize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcpucachelinesize/"
description: "SDL_GetCPUCacheLineSize – Determine the L1 cache line size of the CPU."
---

<p>SDL_GetCPUCacheLineSize – Determine the L1 cache line size of the CPU.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_cpuinfo.h&gt;
int SDL_GetCPUCacheLineSize(void);</code></pre><h2>DESCRIPTION</h2>
<p>This is useful for determining multi-threaded structure padding or SIMD prefetch sizes.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the L1 cache line size of the CPU, in bytes.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
