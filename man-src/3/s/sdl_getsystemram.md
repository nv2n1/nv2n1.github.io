---
title: "SDL_GetSystemRAM(3)"
name: "sdl_getsystemram"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsystemram/"
description: "SDL_GetSystemRAM – Get the amount of RAM configured in the system."
---

<p>SDL_GetSystemRAM – Get the amount of RAM configured in the system.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_cpuinfo.h&gt;
int SDL_GetSystemRAM(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the amount of RAM configured in the system in MiB.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
