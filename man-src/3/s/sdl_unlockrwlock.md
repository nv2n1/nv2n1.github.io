---
title: "SDL_UnlockRWLock(3)"
name: "sdl_unlockrwlock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unlockrwlock/"
description: "SDL_UnlockRWLock – Unlock the read/write lock."
---

<p>SDL_UnlockRWLock – Unlock the read/write lock.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
void SDL_UnlockRWLock(SDL_RWLock *rwlock);</code></pre><h2>DESCRIPTION</h2>
<p>Use this function to unlock the rwlock, whether it was locked for read-only or write operations.</p>
<p>It is legal for the owning thread to lock an already-locked read-only lock. It must unlock it the same number of times before it is actually made available for other threads in the system (this is known as a &quot;recursive rwlock&quot;).</p>
<p>It is illegal to unlock a rwlock that has not been locked by the current thread, and doing so results in undefined behavior.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>rwlock</i></dt> 
<dd>the rwlock to unlock.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This call must be paired with a previous locking call on the same thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LockRWLockForReading</b>(3), <b>SDL_LockRWLockForWriting</b>(3), <b>SDL_TryLockRWLockForReading</b>(3), <b>SDL_TryLockRWLockForWriting</b>(3)</p>
