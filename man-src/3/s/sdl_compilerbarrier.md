---
title: "SDL_CompilerBarrier(3)"
name: "sdl_compilerbarrier"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_compilerbarrier/"
description: "SDL_CompilerBarrier – Mark a compiler barrier."
---

<p>SDL_CompilerBarrier – Mark a compiler barrier.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
#define SDL_CompilerBarrier() DoCompilerSpecificReadWriteBarrier()</code></pre><h2>DESCRIPTION</h2>
<p>A compiler barrier prevents the compiler from reordering reads and writes to globally visible variables across the call.</p>
<p>This macro only prevents the compiler from reordering reads and writes, it does not prevent the CPU from reordering reads and writes. However, all of the atomic operations that modify memory are full memory barriers.</p>
 <h2>THREAD SAFETY</h2>
<p>Obviously this macro is safe to use from any thread at any time, but if you find yourself needing this, you are probably dealing with some very sensitive code; be careful!</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
