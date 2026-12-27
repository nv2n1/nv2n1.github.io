---
title: "SDL_WaitCondition(3)"
name: "sdl_waitcondition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_waitcondition/"
description: "SDL_WaitCondition – Wait until a condition variable is signaled."
---

<p>SDL_WaitCondition – Wait until a condition variable is signaled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
void SDL_WaitCondition(SDL_Condition *cond, SDL_Mutex *mutex);</code></pre><h2>DESCRIPTION</h2>
<p>This function unlocks the specified <b>mutex</b> and waits for another thread to call <b>SDL_SignalCondition</b>() or <b>SDL_BroadcastCondition</b>() on the condition variable <b>cond</b>. Once the condition variable is signaled, the mutex is re-locked and the function returns.</p>
<p>The mutex must be locked before calling this function. Locking the mutex recursively (more than once) is not supported and leads to undefined behavior.</p>
<p>This function is the equivalent of calling <b>SDL_WaitConditionTimeout</b>() with a time length of -1.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>cond</i></dt> 
<dd>the condition variable to wait on.</dd> 
<dt><i>mutex</i></dt> 
<dd>the mutex used to coordinate thread access.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BroadcastCondition</b>(3), <b>SDL_SignalCondition</b>(3), <b>SDL_WaitConditionTimeout</b>(3)</p>
