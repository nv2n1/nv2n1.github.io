---
title: "SDL_GetNumLogicalCPUCores(3)"
name: "sdl_getnumlogicalcpucores"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getnumlogicalcpucores/"
description: "SDL_GetNumLogicalCPUCores – Get the number of logical CPU cores available."
---

<p>SDL_GetNumLogicalCPUCores – Get the number of logical CPU cores available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_cpuinfo.h&gt;
int SDL_GetNumLogicalCPUCores(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the total number of logical CPU cores. On CPUs that include technologies such as hyperthreading, the number of logical cores may be more than the number of physical cores.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
