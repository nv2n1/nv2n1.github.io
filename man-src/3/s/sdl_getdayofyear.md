---
title: "SDL_GetDayOfYear(3)"
name: "sdl_getdayofyear"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getdayofyear/"
description: "SDL_GetDayOfYear – Get the day of year for a calendar date."
---

<p>SDL_GetDayOfYear – Get the day of year for a calendar date.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_time.h&gt;
int SDL_GetDayOfYear(int year, int month, int day);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>year</i></dt> 
<dd>the year component of the date.</dd> 
<dt><i>month</i></dt> 
<dd>the month component of the date.</dd> 
<dt><i>day</i></dt> 
<dd>the day component of the date.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the day of year [0-365] if the date is valid or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
