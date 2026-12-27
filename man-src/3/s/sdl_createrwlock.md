---
title: "SDL_CreateRWLock(3)"
name: "sdl_createrwlock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createrwlock/"
description: "SDL_CreateRWLock – Create a new read/write lock."
---

<p>SDL_CreateRWLock – Create a new read/write lock.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
SDL_RWLock * SDL_CreateRWLock(void);</code></pre><h2>DESCRIPTION</h2>
<p>A read/write lock is useful for situations where you have multiple threads trying to access a resource that is rarely updated. All threads requesting a read-only lock will be allowed to run in parallel; if a thread requests a write lock, it will be provided exclusive access. This makes it safe for multiple threads to use a resource at the same time if they promise not to change it, and when it has to be changed, the rwlock will serve as a gateway to make sure those changes can be made safely.</p>
<p>In the right situation, a rwlock can be more efficient than a mutex, which only lets a single thread proceed at a time, even if it won't be modifying the data.</p>
<p>All newly-created read/write locks begin in the _unlocked_ state.</p>
<p>Calls to <b>SDL_LockRWLockForReading</b>() and <b>SDL_LockRWLockForWriting</b> will not return while the rwlock is locked _for writing_ by another thread. See <b>SDL_TryLockRWLockForReading</b>() and <b>SDL_TryLockRWLockForWriting</b>() to attempt to lock without blocking.</p>
<p>SDL read/write locks are only recursive for read-only locks! They are not guaranteed to be fair, or provide access in a FIFO manner! They are not guaranteed to favor writers. You may not lock a rwlock for both read-only and write access at the same time from the same thread (so you can't promote your read-only lock to a write lock without unlocking first).</p>
 <h2>RETURN VALUE</h2>
<p>Returns the initialized and unlocked read/write lock or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DestroyRWLock</b>(3), <b>SDL_LockRWLockForReading</b>(3), <b>SDL_LockRWLockForWriting</b>(3), <b>SDL_TryLockRWLockForReading</b>(3), <b>SDL_TryLockRWLockForWriting</b>(3), <b>SDL_UnlockRWLock</b>(3)</p>
