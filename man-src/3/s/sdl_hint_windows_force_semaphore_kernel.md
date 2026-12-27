---
title: "SDL_HINT_WINDOWS_FORCE_SEMAPHORE_KERNEL(3)"
name: "sdl_hint_windows_force_semaphore_kernel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_windows_force_semaphore_kernel/"
description: "SDL_HINT_WINDOWS_FORCE_SEMAPHORE_KERNEL – A variable controlling whether SDL uses Kernel Semaphores on Windows."
---

<p>SDL_HINT_WINDOWS_FORCE_SEMAPHORE_KERNEL – A variable controlling whether SDL uses Kernel Semaphores on Windows.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WINDOWS_FORCE_SEMAPHORE_KERNEL "SDL_WINDOWS_FORCE_SEMAPHORE_KERNEL"</code></pre><h2>DESCRIPTION</h2>
<p>Kernel Semaphores are inter-process and require a context switch on every interaction. On Windows 8 and newer, the WaitOnAddress API is available. Using that and atomics to implement semaphores increases performance. SDL will fall back to Kernel Objects on older OS versions or if forced to by this hint.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Use Atomics and WaitOnAddress API when available, otherwise fall back to Kernel Objects. (default)</p>
<p>• &quot;1&quot;: Force the use of Kernel Objects in all cases.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
