---
title: "SDL_MemoryBarrierRelease(3)"
name: "sdl_memorybarrierrelease"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_memorybarrierrelease/"
description: "SDL_MemoryBarrierRelease – Insert a memory release barrier (macro version)."
---

<p>SDL_MemoryBarrierRelease – Insert a memory release barrier (macro version).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
#define SDL_MemoryBarrierRelease() SDL_MemoryBarrierReleaseFunction()</code></pre><h2>DESCRIPTION</h2>
<p>Memory barriers are designed to prevent reads and writes from being reordered by the compiler and being seen out of order on multi-core CPUs.</p>
<p>A typical pattern would be for thread A to write some data and a flag, and for thread B to read the flag and get the data. In this case you would insert a release barrier between writing the data and the flag, guaranteeing that the data write completes no later than the flag is written, and you would insert an acquire barrier between reading the flag and reading the data, to ensure that all the reads associated with the flag have completed.</p>
<p>In this pattern you should always see a release barrier paired with an acquire barrier and you should gate the data reads/writes with a single flag variable.</p>
<p>For more information on these semantics, take a look at the blog post: http://preshing.com/20120913/acquire-and-release-semantics</p>
<p>This is the macro version of this functionality; if possible, SDL will use compiler intrinsics or inline assembly, but some platforms might need to call the function version of this, <b>SDL_MemoryBarrierReleaseFunction</b> to do the heavy lifting. Apps that can use the macro should favor it over the function.</p>
 <h2>THREAD SAFETY</h2>
<p>Obviously this macro is safe to use from any thread at any time, but if you find yourself needing this, you are probably dealing with some very sensitive code; be careful!</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_MemoryBarrierAcquire</b>(3), <b>SDL_MemoryBarrierReleaseFunction</b>(3)</p>
