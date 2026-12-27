---
title: "SDL_NSTimerCallback(3)"
name: "sdl_nstimercallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_nstimercallback/"
description: "SDL_NSTimerCallback – Function prototype for the nanosecond timer callback function."
---

<p>SDL_NSTimerCallback – Function prototype for the nanosecond timer callback function.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
typedef Uint64 (SDLCALL *SDL_NSTimerCallback)(void *userdata, SDL_TimerID timerID, Uint64 interval);</code></pre><h2>DESCRIPTION</h2>
<p>The callback function is passed the current timer interval and returns the next timer interval, in nanoseconds. If the returned value is the same as the one passed in, the periodic alarm continues, otherwise a new alarm is scheduled. If the callback returns 0, the periodic alarm is canceled and will be removed.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>an arbitrary pointer provided by the app through <b>SDL_AddTimer</b>, for its own use.</dd> 
<dt><i>timerID</i></dt> 
<dd>the current timer being processed.</dd> 
<dt><i>interval</i></dt> 
<dd>the current callback time interval.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the new callback time interval, or 0 to disable further runs of the callback.</p>
 <h2>THREAD SAFETY</h2>
<p>SDL may call this callback at any time from a background thread; the application is responsible for locking resources the callback touches that need to be protected.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddTimerNS</b>(3)</p>
