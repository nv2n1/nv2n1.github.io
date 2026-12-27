---
title: "SDL_LockRWLockForWriting(3)"
name: "sdl_lockrwlockforwriting"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_lockrwlockforwriting/"
description: "SDL_LockRWLockForWriting – Lock the read/write lock for _write_ operations."
---

<p>SDL_LockRWLockForWriting – Lock the read/write lock for _write_ operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
void SDL_LockRWLockForWriting(SDL_RWLock *rwlock);</code></pre><h2>DESCRIPTION</h2>
<p>This will block until the rwlock is available, which is to say it is not locked for reading or writing by any other thread. Only one thread may hold the lock when it requests write access; all other threads, whether they also want to write or only want read-only access, must wait until the writer thread has released the lock.</p>
<p>It is illegal for the owning thread to lock an already-locked rwlock for writing (read-only may be locked recursively, writing can not). Doing so results in undefined behavior.</p>
<p>It is illegal to request a write lock from a thread that already holds a read-only lock. Doing so results in undefined behavior. Unlock the read-only lock before requesting a write lock.</p>
<p>This function does not fail; if rwlock is NULL, it will return immediately having locked nothing. If the rwlock is valid, this function will always block until it can lock the mutex, and return with it locked.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>rwlock</i></dt> 
<dd>the read/write lock to lock.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LockRWLockForReading</b>(3), <b>SDL_TryLockRWLockForWriting</b>(3), <b>SDL_UnlockRWLock</b>(3)</p>
