---
title: "sdl_getticks(3)"
name: "sdl_getticks"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getticks/"
description: "SDL_GetTicks – Get the number of milliseconds that have elapsed since the SDL library initialization."
---

<p>SDL_GetTicks – Get the number of milliseconds that have elapsed since the SDL library initialization.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
Uint64 SDL_GetTicks(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns an unsigned 64‑bit integer that represents the number of milliseconds that have elapsed since the SDL library was initialized (typically via a call to <b>SDL_Init</b>).</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTicksNS</b>(3)</p>
