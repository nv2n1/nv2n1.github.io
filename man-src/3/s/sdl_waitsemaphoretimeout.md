---
title: "SDL_WaitSemaphoreTimeout(3)"
name: "sdl_waitsemaphoretimeout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_waitsemaphoretimeout/"
description: "SDL_WaitSemaphoreTimeout – Wait until a semaphore has a positive value and then decrements it."
---

<p>SDL_WaitSemaphoreTimeout – Wait until a semaphore has a positive value and then decrements it.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
bool SDL_WaitSemaphoreTimeout(SDL_Semaphore *sem, Sint32 timeoutMS);</code></pre><h2>DESCRIPTION</h2>
<p>This function suspends the calling thread until either the semaphore pointed to by <b>sem</b> has a positive value or the specified time has elapsed. If the call is successful it will atomically decrement the semaphore value.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sem</i></dt> 
<dd>the semaphore to wait on.</dd> 
<dt><i>timeoutMS</i></dt> 
<dd>the length of the timeout, in milliseconds, or -1 to wait indefinitely.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the wait succeeds or false if the wait times out.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SignalSemaphore</b>(3), <b>SDL_TryWaitSemaphore</b>(3), <b>SDL_WaitSemaphore</b>(3)</p>
