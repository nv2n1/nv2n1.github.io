---
title: "SDL_GetDaysInMonth(3)"
name: "sdl_getdaysinmonth"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdaysinmonth/"
description: "SDL_GetDaysInMonth – Get the number of days in a month for a given year."
---

<p>SDL_GetDaysInMonth – Get the number of days in a month for a given year.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_time.h&gt;
int SDL_GetDaysInMonth(int year, int month);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>year</i></dt> 
<dd>the year.</dd> 
<dt><i>month</i></dt> 
<dd>the month [1-12].</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of days in the requested month or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
