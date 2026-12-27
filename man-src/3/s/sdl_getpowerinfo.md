---
title: "SDL_GetPowerInfo(3)"
name: "sdl_getpowerinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getpowerinfo/"
description: "SDL_GetPowerInfo – Get the current power supply details."
---

<p>SDL_GetPowerInfo – Get the current power supply details.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_power.h&gt;
SDL_PowerState SDL_GetPowerInfo(int *seconds, int *percent);</code></pre><h2>DESCRIPTION</h2>
<p>You should never take a battery status as absolute truth. Batteries (especially failing batteries) are delicate hardware, and the values reported here are best estimates based on what that hardware reports. It's not uncommon for older batteries to lose stored power much faster than it reports, or completely drain when reporting it has 20 percent left, etc.</p>
<p>Battery status can change at any time; if you are concerned with power state, you should call this function frequently, and perhaps ignore changes until they seem to be stable for a few seconds.</p>
<p>It's possible a platform can only report battery percentage or time left but not both.</p>
<p>On some platforms, retrieving power supply details might be expensive. If you want to display continuous status you could call this function every minute or so.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>seconds</i></dt> 
<dd>a pointer filled in with the seconds of battery life left, or NULL to ignore. This will be filled in with -1 if we can't determine a value or there is no battery.</dd> 
<dt><i>percent</i></dt> 
<dd>a pointer filled in with the percentage of battery life left, between 0 and 100, or NULL to ignore. This will be filled in with -1 when we can't determine a value or there is no battery.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the current battery state or <b>SDL_POWERSTATE_ERROR</b> on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
