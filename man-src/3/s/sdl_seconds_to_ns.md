---
title: "SDL_SECONDS_TO_NS(3)"
name: "sdl_seconds_to_ns"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_seconds_to_ns/"
description: "SDL_SECONDS_TO_NS – Convert seconds to nanoseconds."
---

<p>SDL_SECONDS_TO_NS – Convert seconds to nanoseconds.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
#define SDL_SECONDS_TO_NS(S)    (((Uint64)(S)) * SDL_NS_PER_SECOND)</code></pre><h2>DESCRIPTION</h2>
<p>This only converts whole numbers, not fractional seconds.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>S</i></dt> 
<dd>the number of seconds to convert.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns S, expressed in nanoseconds.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
