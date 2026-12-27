---
title: "SDL_NS_TO_MS(3)"
name: "sdl_ns_to_ms"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_ns_to_ms/"
description: "SDL_NS_TO_MS – Convert nanoseconds to milliseconds."
---

<p>SDL_NS_TO_MS – Convert nanoseconds to milliseconds.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
#define SDL_NS_TO_MS(NS)        ((NS) / SDL_NS_PER_MS)</code></pre><h2>DESCRIPTION</h2>
<p>This performs a division, so the results can be dramatically different if <b>NS</b> is an integer or floating point value.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>NS</i></dt> 
<dd>the number of nanoseconds to convert.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns NS, expressed in milliseconds.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
