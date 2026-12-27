---
title: "SDL_NS_TO_SECONDS(3)"
name: "sdl_ns_to_seconds"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_ns_to_seconds/"
description: "SDL_NS_TO_SECONDS – Convert nanoseconds to seconds."
---

<p>SDL_NS_TO_SECONDS – Convert nanoseconds to seconds.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
#define SDL_NS_TO_SECONDS(NS)   ((NS) / SDL_NS_PER_SECOND)</code></pre><h2>DESCRIPTION</h2>
<p>This performs a division, so the results can be dramatically different if <b>NS</b> is an integer or floating point value.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>NS</i></dt> 
<dd>the number of nanoseconds to convert.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns NS, expressed in seconds.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
