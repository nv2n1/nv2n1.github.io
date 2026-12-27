---
title: "SDL_HasARMSIMD(3)"
name: "sdl_hasarmsimd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hasarmsimd/"
description: "SDL_HasARMSIMD – Determine whether the CPU has ARM SIMD (ARMv6) features."
---

<p>SDL_HasARMSIMD – Determine whether the CPU has ARM SIMD (ARMv6) features.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_cpuinfo.h&gt;
bool SDL_HasARMSIMD(void);</code></pre><h2>DESCRIPTION</h2>
<p>This is different from ARM NEON, which is a different instruction set.</p>
<p>This always returns false on CPUs that aren't using ARM instruction sets.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true if the CPU has ARM SIMD features or false if not.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HasNEON</b>(3)</p>
