---
title: "SDL_UnlockMutex(3)"
name: "sdl_unlockmutex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unlockmutex/"
description: "SDL_UnlockMutex – Unlock the mutex."
---

<p>SDL_UnlockMutex – Unlock the mutex.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
void SDL_UnlockMutex(SDL_Mutex *mutex);</code></pre><h2>DESCRIPTION</h2>
<p>It is legal for the owning thread to lock an already-locked mutex. It must unlock it the same number of times before it is actually made available for other threads in the system (this is known as a &quot;recursive mutex&quot;).</p>
<p>It is illegal to unlock a mutex that has not been locked by the current thread, and doing so results in undefined behavior.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mutex</i></dt> 
<dd>the mutex to unlock.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This call must be paired with a previous locking call on the same thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LockMutex</b>(3), <b>SDL_TryLockMutex</b>(3)</p>
