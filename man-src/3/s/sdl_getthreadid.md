---
title: "sdl_getthreadid(3)"
name: "sdl_getthreadid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getthreadid/"
description: "SDL_GetThreadID – Get the thread identifier for the specified thread."
---

<p>SDL_GetThreadID – Get the thread identifier for the specified thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
SDL_ThreadID SDL_GetThreadID(SDL_Thread *thread);</code></pre><h2>DESCRIPTION</h2>
<p>This thread identifier is as reported by the underlying operating system. If SDL is running on a platform that does not support threads the return value will always be zero.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>thread</i></dt> 
<dd>the thread to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the ID of the specified thread, or the ID of the current thread if <b>thread</b> is NULL.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetCurrentThreadID</b>(3)</p>
