---
title: "SDL_GetTicksNS(3)"
name: "sdl_getticksns"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getticksns/"
description: "SDL_GetTicksNS – Get the number of nanoseconds since SDL library initialization."
---

<p>SDL_GetTicksNS – Get the number of nanoseconds since SDL library initialization.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
Uint64 SDL_GetTicksNS(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns an unsigned 64-bit value representing the number of nanoseconds since the SDL library initialized.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
