---
title: "SDL_GetSemaphoreValue(3)"
name: "sdl_getsemaphorevalue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getsemaphorevalue/"
description: "SDL_GetSemaphoreValue – Get the current value of a semaphore."
---

<p>SDL_GetSemaphoreValue – Get the current value of a semaphore.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
Uint32 SDL_GetSemaphoreValue(SDL_Semaphore *sem);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sem</i></dt> 
<dd>the semaphore to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the current value of the semaphore.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
