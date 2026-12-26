---
title: "sdl_destroymutex(3)"
name: "sdl_destroymutex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroymutex/"
description: "SDL_DestroyMutex – Destroy a mutex created with SDL_CreateMutex()."
---

<p>SDL_DestroyMutex – Destroy a mutex created with <b>SDL_CreateMutex</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
void SDL_DestroyMutex(SDL_Mutex *mutex);</code></pre><h2>DESCRIPTION</h2>
<p>This function must be called on any mutex that is no longer needed. Failure to destroy a mutex will result in a system memory or resource leak. While it is safe to destroy a mutex that is _unlocked_, it is not safe to attempt to destroy a locked mutex, and may result in undefined behavior depending on the platform.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mutex</i></dt> 
<dd>the mutex to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_createmutex/">SDL_CreateMutex</a></b>(3)</p>
