---
title: "SDL_GetCurrentThreadID(3)"
name: "sdl_getcurrentthreadid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getcurrentthreadid/"
description: "SDL_GetCurrentThreadID – Get the thread identifier for the current thread."
---

<p>SDL_GetCurrentThreadID – Get the thread identifier for the current thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
SDL_ThreadID SDL_GetCurrentThreadID(void);</code></pre><h2>DESCRIPTION</h2>
<p>This thread identifier is as reported by the underlying operating system. If SDL is running on a platform that does not support threads the return value will always be zero.</p>
<p>This function also returns a valid thread ID when called from the main thread.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the ID of the current thread.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_getthreadid/">SDL_GetThreadID</a></b>(3)</p>
