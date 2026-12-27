---
title: "SDL_WaitSemaphore(3)"
name: "sdl_waitsemaphore"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_waitsemaphore/"
description: "SDL_WaitSemaphore – Wait until a semaphore has a positive value and then decrements it."
---

<p>SDL_WaitSemaphore – Wait until a semaphore has a positive value and then decrements it.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
void SDL_WaitSemaphore(SDL_Semaphore *sem);</code></pre><h2>DESCRIPTION</h2>
<p>This function suspends the calling thread until the semaphore pointed to by <b>sem</b> has a positive value, and then atomically decrement the semaphore value.</p>
<p>This function is the equivalent of calling <b>SDL_WaitSemaphoreTimeout</b>() with a time length of -1.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sem</i></dt> 
<dd>the semaphore wait on.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SignalSemaphore</b>(3), <b>SDL_TryWaitSemaphore</b>(3), <b>SDL_WaitSemaphoreTimeout</b>(3)</p>
