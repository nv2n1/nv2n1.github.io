---
title: "SDL_MemoryBarrierAcquire(3)"
name: "sdl_memorybarrieracquire"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_memorybarrieracquire/"
description: "SDL_MemoryBarrierAcquire – Insert a memory acquire barrier (macro version)."
---

<p>SDL_MemoryBarrierAcquire – Insert a memory acquire barrier (macro version).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
#define SDL_MemoryBarrierAcquire() SDL_MemoryBarrierAcquireFunction()</code></pre><h2>DESCRIPTION</h2>
<p>Please see <b>SDL_MemoryBarrierRelease</b> for the details on what memory barriers are and when to use them.</p>
<p>This is the macro version of this functionality; if possible, SDL will use compiler intrinsics or inline assembly, but some platforms might need to call the function version of this, <b>SDL_MemoryBarrierAcquireFunction</b>, to do the heavy lifting. Apps that can use the macro should favor it over the function.</p>
 <h2>THREAD SAFETY</h2>
<p>Obviously this macro is safe to use from any thread at any time, but if you find yourself needing this, you are probably dealing with some very sensitive code; be careful!</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_MemoryBarrierRelease</b>(3), <b>SDL_MemoryBarrierAcquireFunction</b>(3)</p>
