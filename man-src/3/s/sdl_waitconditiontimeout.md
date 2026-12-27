---
title: "SDL_WaitConditionTimeout(3)"
name: "sdl_waitconditiontimeout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_waitconditiontimeout/"
description: "SDL_WaitConditionTimeout – Wait until a condition variable is signaled or a certain time has passed."
---

<p>SDL_WaitConditionTimeout – Wait until a condition variable is signaled or a certain time has passed.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
bool SDL_WaitConditionTimeout(SDL_Condition *cond,
                    SDL_Mutex *mutex, Sint32 timeoutMS);</code></pre><h2>DESCRIPTION</h2>
<p>This function unlocks the specified <b>mutex</b> and waits for another thread to call <b>SDL_SignalCondition</b>() or <b>SDL_BroadcastCondition</b>() on the condition variable <b>cond</b>, or for the specified time to elapse. Once the condition variable is signaled or the time elapsed, the mutex is re-locked and the function returns.</p>
<p>The mutex must be locked before calling this function. Locking the mutex recursively (more than once) is not supported and leads to undefined behavior.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>cond</i></dt> 
<dd>the condition variable to wait on.</dd> 
<dt><i>mutex</i></dt> 
<dd>the mutex used to coordinate thread access.</dd> 
<dt><i>timeoutMS</i></dt> 
<dd>the maximum time to wait, in milliseconds, or -1 to wait indefinitely.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the condition variable is signaled, false if the condition is not signaled in the allotted time.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BroadcastCondition</b>(3), <b>SDL_SignalCondition</b>(3), <b>SDL_WaitCondition</b>(3)</p>
