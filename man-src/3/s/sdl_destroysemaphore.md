---
title: "sdl_destroysemaphore(3)"
name: "sdl_destroysemaphore"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroysemaphore/"
description: "SDL_DestroySemaphore – Destroy a semaphore."
---

<p>SDL_DestroySemaphore – Destroy a semaphore.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
void SDL_DestroySemaphore(SDL_Semaphore *sem);</code></pre><h2>DESCRIPTION</h2>
<p>It is not safe to destroy a semaphore if there are threads currently waiting on it.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sem</i></dt> 
<dd>the semaphore to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_createsemaphore/">SDL_CreateSemaphore</a></b>(3)</p>
