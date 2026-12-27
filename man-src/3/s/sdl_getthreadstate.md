---
title: "SDL_GetThreadState(3)"
name: "sdl_getthreadstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getthreadstate/"
description: "SDL_GetThreadState – Get the current state of a thread."
---

<p>SDL_GetThreadState – Get the current state of a thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
SDL_ThreadState SDL_GetThreadState(SDL_Thread *thread);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>thread</i></dt> 
<dd>the thread to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the current state of a thread, or <b>SDL_THREAD_UNKNOWN</b> if the thread isn't valid.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ThreadState</b>(3type)</p>
