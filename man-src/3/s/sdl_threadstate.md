---
title: "SDL_ThreadState(3)"
name: "sdl_threadstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_threadstate/"
description: "SDL_ThreadState – The SDL thread state."
---

<p>SDL_ThreadState – The SDL thread state.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
typedef enum SDL_ThreadState
{
    SDL_THREAD_UNKNOWN,     /**&lt; The thread is not valid */
    SDL_THREAD_ALIVE,       /**&lt; The thread is currently running */
    SDL_THREAD_DETACHED,    /**&lt; The thread is detached and can't be waited on */
    SDL_THREAD_COMPLETE     /**&lt; The thread has finished and should be cleaned up with SDL_WaitThread() */
} SDL_ThreadState;</code></pre><h2>DESCRIPTION</h2>
<p>The current state of a thread can be checked by calling <b>SDL_GetThreadState</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetThreadState</b>(3)</p>
