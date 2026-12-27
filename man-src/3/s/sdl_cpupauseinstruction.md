---
title: "SDL_CPUPauseInstruction(3)"
name: "sdl_cpupauseinstruction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_cpupauseinstruction/"
description: "SDL_CPUPauseInstruction – A macro to insert a CPU-specific \"pause\" instruction into the program."
---

<p>SDL_CPUPauseInstruction – A macro to insert a CPU-specific &quot;pause&quot; instruction into the program.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
#define SDL_CPUPauseInstruction() DoACPUPauseInACompilerAndArchitectureSpecificWay</code></pre><h2>DESCRIPTION</h2>
<p>This can be useful in busy-wait loops, as it serves as a hint to the CPU as to the program's intent; some CPUs can use this to do more efficient processing. On some platforms, this doesn't do anything, so using this macro might just be a harmless no-op.</p>
<p>Note that if you are busy-waiting, there are often more-efficient approaches with other synchronization primitives: mutexes, semaphores, condition variables, etc.</p>
 <h2>THREAD SAFETY</h2>
<p>This macro is safe to use from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
