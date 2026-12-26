---
title: "sdl_threadid(3)"
name: "sdl_threadid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_threadid/"
description: "SDL_ThreadID – A unique numeric ID that identifies a thread."
---

<p>SDL_ThreadID – A unique numeric ID that identifies a thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
typedef Uint64 SDL_ThreadID;</code></pre><h2>DESCRIPTION</h2>
<p>These are different from <b>SDL_Thread</b> objects, which are generally what an application will operate on, but having a way to uniquely identify a thread can be useful at times.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_getthreadid/">SDL_GetThreadID</a></b>(3), <b>SDL_GetCurrentThreadID</b>(3)</p>
