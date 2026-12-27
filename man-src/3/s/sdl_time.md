---
title: "SDL_Time(3)"
name: "sdl_time"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_time/"
description: "SDL_Time – SDL times are signed, 64-bit integers representing nanoseconds since the Unix epoch (Jan 1, 1970)."
---

<p>SDL_Time – SDL times are signed, 64-bit integers representing nanoseconds since the Unix epoch (Jan 1, 1970).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
typedef Sint64 SDL_Time;
#define SDL_MAX_TIME SDL_MAX_SINT64
#define SDL_MIN_TIME SDL_MIN_SINT64</code></pre><h2>DESCRIPTION</h2>
<p>They can be converted between POSIX time_t values with <b>SDL_NS_TO_SECONDS</b>() and <b>SDL_SECONDS_TO_NS</b>(), and between Windows FILETIME values with <b>SDL_TimeToWindows</b>() and <b>SDL_TimeFromWindows</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_MAX_SINT64</b>(3), <b>SDL_MIN_SINT64</b>(3)</p>
