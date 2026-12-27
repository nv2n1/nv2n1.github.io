---
title: "SDL_GetSIMDAlignment(3)"
name: "sdl_getsimdalignment"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsimdalignment/"
description: "SDL_GetSIMDAlignment – Report the alignment this system needs for SIMD allocations."
---

<p>SDL_GetSIMDAlignment – Report the alignment this system needs for SIMD allocations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_cpuinfo.h&gt;
size_t SDL_GetSIMDAlignment(void);</code></pre><h2>DESCRIPTION</h2>
<p>This will return the minimum number of bytes to which a pointer must be aligned to be compatible with SIMD instructions on the current machine. For example, if the machine supports SSE only, it will return 16, but if it supports AVX-512F, it'll return 64 (etc). This only reports values for instruction sets SDL knows about, so if your SDL build doesn't have <b>SDL_HasAVX512F</b>(), then it might return 16 for the SSE support it sees and not 64 for the AVX-512 instructions that exist but SDL doesn't know about. Plan accordingly.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the alignment in bytes needed for available, known SIMD instructions.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_aligned_alloc</b>(3), <b>SDL_aligned_free</b>(3)</p>
