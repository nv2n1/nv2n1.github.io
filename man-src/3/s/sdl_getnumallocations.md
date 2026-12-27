---
title: "SDL_GetNumAllocations(3)"
name: "sdl_getnumallocations"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getnumallocations/"
description: "SDL_GetNumAllocations – Get the number of outstanding (unfreed) allocations."
---

<p>SDL_GetNumAllocations – Get the number of outstanding (unfreed) allocations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
int SDL_GetNumAllocations(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the number of allocations or -1 if allocation counting is disabled.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
