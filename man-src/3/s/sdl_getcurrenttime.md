---
title: "SDL_GetCurrentTime(3)"
name: "sdl_getcurrenttime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcurrenttime/"
description: "SDL_GetCurrentTime – Gets the current value of the system realtime clock in nanoseconds since Jan 1, 1970 in Universal Coordinated Time (UTC)."
---

<p>SDL_GetCurrentTime – Gets the current value of the system realtime clock in nanoseconds since Jan 1, 1970 in Universal Coordinated Time (UTC).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_time.h&gt;
bool SDL_GetCurrentTime(SDL_Time *ticks);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>ticks</i></dt> 
<dd>the <b>SDL_Time</b> to hold the returned tick count.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
