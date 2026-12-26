---
title: "sdl_createmutex(3)"
name: "sdl_createmutex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createmutex/"
description: "SDL_CreateMutex – Create a new mutex."
---

<p>SDL_CreateMutex – Create a new mutex.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
SDL_Mutex * SDL_CreateMutex(void);</code></pre><h2>DESCRIPTION</h2>
<p>All newly-created mutexes begin in the _unlocked_ state.</p>
<p>Calls to <b>SDL_LockMutex</b>() will not return while the mutex is locked by another thread. See <b>SDL_TryLockMutex</b>() to attempt to lock without blocking.</p>
<p>SDL mutexes are reentrant.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the initialized and unlocked mutex or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_destroymutex/">SDL_DestroyMutex</a></b>(3), <b>SDL_LockMutex</b>(3), <b>SDL_TryLockMutex</b>(3), <b>SDL_UnlockMutex</b>(3)</p>
