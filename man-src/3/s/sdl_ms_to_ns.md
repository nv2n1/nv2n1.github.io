---
title: "SDL_MS_TO_NS(3)"
name: "sdl_ms_to_ns"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_ms_to_ns/"
description: "SDL_MS_TO_NS – Convert milliseconds to nanoseconds."
---

<p>SDL_MS_TO_NS – Convert milliseconds to nanoseconds.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
#define SDL_MS_TO_NS(MS)        (((Uint64)(MS)) * SDL_NS_PER_MS)</code></pre><h2>DESCRIPTION</h2>
<p>This only converts whole numbers, not fractional milliseconds.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>MS</i></dt> 
<dd>the number of milliseconds to convert.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns MS, expressed in nanoseconds.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
