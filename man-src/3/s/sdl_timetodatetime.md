---
title: "SDL_TimeToDateTime(3)"
name: "sdl_timetodatetime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_timetodatetime/"
description: "SDL_TimeToDateTime – Converts an SDL_Time in nanoseconds since the epoch to a calendar time in the SDL_DateTime format."
---

<p>SDL_TimeToDateTime – Converts an <b>SDL_Time</b> in nanoseconds since the epoch to a calendar time in the <b>SDL_DateTime</b> format.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_time.h&gt;
bool SDL_TimeToDateTime(SDL_Time ticks, SDL_DateTime *dt, bool localTime);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>ticks</i></dt> 
<dd>the <b>SDL_Time</b> to be converted.</dd> 
<dt><i>dt</i></dt> 
<dd>the resulting <b>SDL_DateTime</b>.  </dd> 
<dt><i>localTime</i></dt> 
<dd>the resulting <b>SDL_DateTime</b> will be expressed in local time if true, otherwise it will be in Universal Coordinated Time (UTC).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
