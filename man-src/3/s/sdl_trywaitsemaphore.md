---
title: "SDL_TryWaitSemaphore(3)"
name: "sdl_trywaitsemaphore"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_trywaitsemaphore/"
description: "SDL_TryWaitSemaphore – See if a semaphore has a positive value and decrement it if it does."
---

<p>SDL_TryWaitSemaphore – See if a semaphore has a positive value and decrement it if it does.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
bool SDL_TryWaitSemaphore(SDL_Semaphore *sem);</code></pre><h2>DESCRIPTION</h2>
<p>This function checks to see if the semaphore pointed to by <b>sem</b> has a positive value and atomically decrements the semaphore value if it does. If the semaphore doesn't have a positive value, the function immediately returns false.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sem</i></dt> 
<dd>the semaphore to wait on.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if the wait succeeds, false if the wait would block.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SignalSemaphore</b>(3), <b>SDL_WaitSemaphore</b>(3), <b>SDL_WaitSemaphoreTimeout</b>(3)</p>
