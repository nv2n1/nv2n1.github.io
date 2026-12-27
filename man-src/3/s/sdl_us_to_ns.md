---
title: "SDL_US_TO_NS(3)"
name: "sdl_us_to_ns"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_us_to_ns/"
description: "SDL_US_TO_NS – Convert microseconds to nanoseconds."
---

<p>SDL_US_TO_NS – Convert microseconds to nanoseconds.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
#define SDL_US_TO_NS(US)        (((Uint64)(US)) * SDL_NS_PER_US)</code></pre><h2>DESCRIPTION</h2>
<p>This only converts whole numbers, not fractional microseconds.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>US</i></dt> 
<dd>the number of microseconds to convert.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns US, expressed in nanoseconds.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
