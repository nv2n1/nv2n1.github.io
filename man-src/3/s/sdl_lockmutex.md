---
title: "SDL_LockMutex(3)"
name: "sdl_lockmutex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_lockmutex/"
description: "SDL_LockMutex – Lock the mutex."
---

<p>SDL_LockMutex – Lock the mutex.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
void SDL_LockMutex(SDL_Mutex *mutex);</code></pre><h2>DESCRIPTION</h2>
<p>This will block until the mutex is available, which is to say it is in the unlocked state and the OS has chosen the caller as the next thread to lock it. Of all threads waiting to lock the mutex, only one may do so at a time.</p>
<p>It is legal for the owning thread to lock an already-locked mutex. It must unlock it the same number of times before it is actually made available for other threads in the system (this is known as a &quot;recursive mutex&quot;).</p>
<p>This function does not fail; if mutex is NULL, it will return immediately having locked nothing. If the mutex is valid, this function will always block until it can lock the mutex, and return with it locked.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mutex</i></dt> 
<dd>the mutex to lock.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_TryLockMutex</b>(3), <b>SDL_UnlockMutex</b>(3)</p>
