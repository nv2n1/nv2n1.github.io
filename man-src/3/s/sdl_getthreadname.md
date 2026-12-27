---
title: "SDL_GetThreadName(3)"
name: "sdl_getthreadname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getthreadname/"
description: "SDL_GetThreadName – Get the thread name as it was specified in SDL_CreateThread()."
---

<p>SDL_GetThreadName – Get the thread name as it was specified in <b>SDL_CreateThread</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
const char * SDL_GetThreadName(SDL_Thread *thread);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>thread</i></dt> 
<dd>the thread to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a UTF-8 string that names the specified thread, or NULL if it doesn't have a name.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
