---
title: "SDL_DestroyRWLock(3)"
name: "sdl_destroyrwlock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroyrwlock/"
description: "SDL_DestroyRWLock – Destroy a read/write lock created with SDL_CreateRWLock()."
---

<p>SDL_DestroyRWLock – Destroy a read/write lock created with <b>SDL_CreateRWLock</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
void SDL_DestroyRWLock(SDL_RWLock *rwlock);</code></pre><h2>DESCRIPTION</h2>
<p>This function must be called on any read/write lock that is no longer needed. Failure to destroy a rwlock will result in a system memory or resource leak. While it is safe to destroy a rwlock that is _unlocked_, it is not safe to attempt to destroy a locked rwlock, and may result in undefined behavior depending on the platform.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>rwlock</i></dt> 
<dd>the rwlock to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateRWLock</b>(3)</p>
