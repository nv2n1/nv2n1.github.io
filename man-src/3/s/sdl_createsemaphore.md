---
title: "sdl_createsemaphore(3)"
name: "sdl_createsemaphore"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createsemaphore/"
description: "SDL_CreateSemaphore – Create a semaphore."
---

<p>SDL_CreateSemaphore – Create a semaphore.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
SDL_Semaphore * SDL_CreateSemaphore(Uint32 initial_value);</code></pre><h2>DESCRIPTION</h2>
<p>This function creates a new semaphore and initializes it with the value <b>initial_value</b>. Each wait operation on the semaphore will atomically decrement the semaphore value and potentially block if the semaphore value is 0. Each post operation will atomically increment the semaphore value and wake waiting threads and allow them to retry the wait operation.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>initial_value</i></dt> 
<dd>the starting value of the semaphore.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a new semaphore or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_destroysemaphore/">SDL_DestroySemaphore</a></b>(3), <b>SDL_SignalSemaphore</b>(3), <b>SDL_TryWaitSemaphore</b>(3), <b>SDL_GetSemaphoreValue</b>(3), <b>SDL_WaitSemaphore</b>(3), <b>SDL_WaitSemaphoreTimeout</b>(3)</p>
