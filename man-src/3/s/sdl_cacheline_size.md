---
title: "SDL_CACHELINE_SIZE(3)"
name: "sdl_cacheline_size"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_cacheline_size/"
description: "SDL_CACHELINE_SIZE – A guess for the cacheline size used for padding."
---

<p>SDL_CACHELINE_SIZE – A guess for the cacheline size used for padding.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_cpuinfo.h&gt;
#define SDL_CACHELINE_SIZE  128</code></pre><h2>DESCRIPTION</h2>
<p>Most x86 processors have a 64 byte cache line. The 64-bit PowerPC processors have a 128 byte cache line. We use the larger value to be generally safe.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
