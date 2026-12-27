---
title: "SDL_GetSystemPageSize(3)"
name: "sdl_getsystempagesize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsystempagesize/"
description: "SDL_GetSystemPageSize – Report the size of a page of memory."
---

<p>SDL_GetSystemPageSize – Report the size of a page of memory.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_cpuinfo.h&gt;
int SDL_GetSystemPageSize(void);</code></pre><h2>DESCRIPTION</h2>
<p>Different platforms might have different memory page sizes. In current times, 4 kilobytes is not unusual, but newer systems are moving to larger page sizes, and esoteric platforms might have any unexpected size.</p>
<p>Note that this function can return 0, which means SDL can't determine the page size on this platform. It will _not_ set an error string to be retrieved with <b>SDL_GetError</b>() in this case! In this case, defaulting to 4096 is often a reasonable option.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the size of a single page of memory, in bytes, or 0 if SDL can't determine this information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.4.0.</p>
