---
title: "SDL_GetDayOfWeek(3)"
name: "sdl_getdayofweek"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdayofweek/"
description: "SDL_GetDayOfWeek – Get the day of week for a calendar date."
---

<p>SDL_GetDayOfWeek – Get the day of week for a calendar date.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_time.h&gt;
int SDL_GetDayOfWeek(int year, int month, int day);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>year</i></dt> 
<dd>the year component of the date.</dd> 
<dt><i>month</i></dt> 
<dd>the month component of the date.</dd> 
<dt><i>day</i></dt> 
<dd>the day component of the date.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a value between 0 and 6 (0 being Sunday) if the date is valid or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
