---
title: "SDL_GetPerformanceCounter(3)"
name: "sdl_getperformancecounter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getperformancecounter/"
description: "SDL_GetPerformanceCounter – Get the current value of the high resolution counter."
---

<p>SDL_GetPerformanceCounter – Get the current value of the high resolution counter.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
Uint64 SDL_GetPerformanceCounter(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function is typically used for profiling.</p>
<p>The counter values are only meaningful relative to each other. Differences between values can be converted to times by using <b>SDL_GetPerformanceFrequency</b>().</p>
 <h2>RETURN VALUE</h2>
<p>Returns the current counter value.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetPerformanceFrequency</b>(3)</p>
