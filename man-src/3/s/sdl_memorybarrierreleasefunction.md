---
title: "SDL_MemoryBarrierReleaseFunction(3)"
name: "sdl_memorybarrierreleasefunction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_memorybarrierreleasefunction/"
description: "SDL_MemoryBarrierReleaseFunction – Insert a memory release barrier (function version)."
---

<p>SDL_MemoryBarrierReleaseFunction – Insert a memory release barrier (function version).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_atomic.h&gt;
void SDL_MemoryBarrierReleaseFunction(void);</code></pre><h2>DESCRIPTION</h2>
<p>Please refer to <b>SDL_MemoryBarrierRelease</b> for details. This is a function version, which might be useful if you need to use this functionality from a scripting language, etc. Also, some of the macro versions call this function behind the scenes, where more heavy lifting can happen inside of SDL. Generally, though, an app written in C/C++/etc should use the macro version, as it will be more efficient.</p>
 <h2>THREAD SAFETY</h2>
<p>Obviously this function is safe to use from any thread at any time, but if you find yourself needing this, you are probably dealing with some very sensitive code; be careful!</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_MemoryBarrierRelease</b>(3)</p>
