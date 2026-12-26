---
title: "sdl_addtimer(3)"
name: "sdl_addtimer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_addtimer/"
description: "SDL_AddTimer – Call a callback function at a future time."
---

<p>SDL_AddTimer – Call a callback function at a future time.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
SDL_TimerID SDL_AddTimer(Uint32 interval, SDL_TimerCallback callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>The callback function is passed the current timer interval and the user supplied parameter from the <b>SDL_AddTimer</b>() call and should return the next timer interval. If the value returned from the callback is 0, the timer is canceled and will be removed.</p>
<p>The callback is run on a separate thread, and for short timeouts can potentially be called before this function returns.</p>
<p>Timers take into account the amount of time it took to execute the callback. For example, if the callback took 250 ms to execute and returned 1000 (ms), the timer would only wait another 750 ms before its next iteration.</p>
<p>Timing may be inexact due to OS scheduling. Be sure to note the current time with <b>SDL_GetTicksNS</b>() or <b>SDL_GetPerformanceCounter</b>() in case your callback needs to adjust for variances.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>interval</i></dt> 
<dd>the timer delay, in milliseconds, passed to <b>callback</b>.  </dd> 
<dt><i>callback</i></dt> 
<dd>the <b>SDL_TimerCallback</b> function to call when the specified <b>interval</b> elapses.</dd> 
<dt><i>userdata</i></dt> 
<dd>a pointer that is passed to <b>callback</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a timer ID or 0 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddTimerNS</b>(3), <b><a href="/docs/linux/man/3-sdl_removetimer/">SDL_RemoveTimer</a></b>(3)</p>
