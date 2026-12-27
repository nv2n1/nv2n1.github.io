---
title: "SDL_DateTimeToTime(3)"
name: "sdl_datetimetotime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_datetimetotime/"
description: "SDL_DateTimeToTime – Converts a calendar time to an SDL_Time in nanoseconds since the epoch."
---

<p>SDL_DateTimeToTime – Converts a calendar time to an <b>SDL_Time</b> in nanoseconds since the epoch.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_time.h&gt;
bool SDL_DateTimeToTime(const SDL_DateTime *dt, SDL_Time *ticks);</code></pre><h2>DESCRIPTION</h2>
<p>This function ignores the day_of_week member of the <b>SDL_DateTime</b> struct, so it may remain unset.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dt</i></dt> 
<dd>the source <b>SDL_DateTime</b>.  </dd> 
<dt><i>ticks</i></dt> 
<dd>the resulting <b>SDL_Time</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
