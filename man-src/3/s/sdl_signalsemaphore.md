---
title: "SDL_SignalSemaphore(3)"
name: "sdl_signalsemaphore"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_signalsemaphore/"
description: "SDL_SignalSemaphore – Atomically increment a semaphore's value and wake waiting threads."
---

<p>SDL_SignalSemaphore – Atomically increment a semaphore's value and wake waiting threads.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
void SDL_SignalSemaphore(SDL_Semaphore *sem);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sem</i></dt> 
<dd>the semaphore to increment.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_TryWaitSemaphore</b>(3), <b>SDL_WaitSemaphore</b>(3), <b>SDL_WaitSemaphoreTimeout</b>(3)</p>
