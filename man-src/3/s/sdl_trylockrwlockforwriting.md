---
title: "SDL_TryLockRWLockForWriting(3)"
name: "sdl_trylockrwlockforwriting"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_trylockrwlockforwriting/"
description: "SDL_TryLockRWLockForWriting – Try to lock a read/write lock _for writing_ without blocking."
---

<p>SDL_TryLockRWLockForWriting – Try to lock a read/write lock _for writing_ without blocking.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
bool SDL_TryLockRWLockForWriting(SDL_RWLock *rwlock);</code></pre><h2>DESCRIPTION</h2>
<p>This works just like <b>SDL_LockRWLockForWriting</b>(), but if the rwlock is not available, then this function returns false immediately.</p>
<p>This technique is useful if you need exclusive access to a resource but don't want to wait for it, and will return to it to try again later.</p>
<p>It is illegal for the owning thread to lock an already-locked rwlock for writing (read-only may be locked recursively, writing can not). Doing so results in undefined behavior.</p>
<p>It is illegal to request a write lock from a thread that already holds a read-only lock. Doing so results in undefined behavior. Unlock the read-only lock before requesting a write lock.</p>
<p>This function returns true if passed a NULL rwlock.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>rwlock</i></dt> 
<dd>the rwlock to try to lock.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false if the lock would block.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LockRWLockForWriting</b>(3), <b>SDL_TryLockRWLockForReading</b>(3), <b>SDL_UnlockRWLock</b>(3)</p>
