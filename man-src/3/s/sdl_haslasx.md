---
title: "SDL_HasLASX(3)"
name: "sdl_haslasx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_haslasx/"
description: "SDL_HasLASX – Determine whether the CPU has LASX (LOONGARCH SIMD) features."
---

<p>SDL_HasLASX – Determine whether the CPU has LASX (LOONGARCH SIMD) features.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_cpuinfo.h&gt;
bool SDL_HasLASX(void);</code></pre><h2>DESCRIPTION</h2>
<p>This always returns false on CPUs that aren't using LOONGARCH instruction sets.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true if the CPU has LOONGARCH LASX features or false if not.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
