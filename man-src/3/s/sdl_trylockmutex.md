---
title: "SDL_TryLockMutex(3)"
name: "sdl_trylockmutex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_trylockmutex/"
description: "SDL_TryLockMutex – Try to lock a mutex without blocking."
---

<p>SDL_TryLockMutex – Try to lock a mutex without blocking.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
bool SDL_TryLockMutex(SDL_Mutex *mutex);</code></pre><h2>DESCRIPTION</h2>
<p>This works just like <b>SDL_LockMutex</b>(), but if the mutex is not available, this function returns false immediately.</p>
<p>This technique is useful if you need exclusive access to a resource but don't want to wait for it, and will return to it to try again later.</p>
<p>This function returns true if passed a NULL mutex.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mutex</i></dt> 
<dd>the mutex to try to lock.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false if the mutex would block.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_LockMutex</b>(3), <b>SDL_UnlockMutex</b>(3)</p>
