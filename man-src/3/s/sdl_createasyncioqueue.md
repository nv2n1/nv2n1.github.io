---
title: "SDL_CreateAsyncIOQueue(3)"
name: "sdl_createasyncioqueue"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createasyncioqueue/"
description: "SDL_CreateAsyncIOQueue – Create a task queue for tracking multiple I/O operations."
---

<p>SDL_CreateAsyncIOQueue – Create a task queue for tracking multiple I/O operations.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_asyncio.h&gt;
SDL_AsyncIOQueue * SDL_CreateAsyncIOQueue(void);</code></pre><h2>DESCRIPTION</h2>
<p>Async I/O operations are assigned to a queue when started. The queue can be checked for completed tasks thereafter.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a new task queue object or NULL if there was an error; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DestroyAsyncIOQueue</b>(3), <b>SDL_GetAsyncIOResult</b>(3), <b>SDL_WaitAsyncIOResult</b>(3)</p>
