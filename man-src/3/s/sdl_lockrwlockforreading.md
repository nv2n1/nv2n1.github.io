---
title: "SDL_LockRWLockForReading(3)"
name: "sdl_lockrwlockforreading"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_lockrwlockforreading/"
description: "SDL_LockRWLockForReading – Lock the read/write lock for _read only_ operations."
---

<p>SDL_LockRWLockForReading – Lock the read/write lock for _read only_ operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
void SDL_LockRWLockForReading(SDL_RWLock *rwlock);</code></pre><h2>DESCRIPTION</h2>
<p>This will block until the rwlock is available, which is to say it is not locked for writing by any other thread. Of all threads waiting to lock the rwlock, all may do so at the same time as long as they are requesting read-only access; if a thread wants to lock for writing, only one may do so at a time, and no other threads, read-only or not, may hold the lock at the same time.</p>
<p>It is legal for the owning thread to lock an already-locked rwlock for reading. It must unlock it the same number of times before it is actually made available for other threads in the system (this is known as a &quot;recursive rwlock&quot;).</p>
<p>Note that locking for writing is not recursive (this is only available to read-only locks).</p>
<p>It is illegal to request a read-only lock from a thread that already holds the write lock. Doing so results in undefined behavior. Unlock the write lock before requesting a read-only lock. (But, of course, if you have the write lock, you don't need further locks to read in any case.)</p>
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
<p><b>SDL_LockRWLockForWriting</b>(3), <b>SDL_TryLockRWLockForReading</b>(3), <b>SDL_UnlockRWLock</b>(3)</p>
