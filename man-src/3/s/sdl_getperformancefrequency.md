---
title: "SDL_GetPerformanceFrequency(3)"
name: "sdl_getperformancefrequency"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getperformancefrequency/"
description: "SDL_GetPerformanceFrequency – Get the count per second of the high resolution counter."
---

<p>SDL_GetPerformanceFrequency – Get the count per second of the high resolution counter.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
Uint64 SDL_GetPerformanceFrequency(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns a platform-specific count per second.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetPerformanceCounter</b>(3)</p>
