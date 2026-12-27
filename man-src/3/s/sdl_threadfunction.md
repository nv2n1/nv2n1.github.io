---
title: "SDL_ThreadFunction(3)"
name: "sdl_threadfunction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_threadfunction/"
description: "SDL_ThreadFunction – The function passed to SDL_CreateThread() as the new thread's entry point."
---

<p>SDL_ThreadFunction – The function passed to <b>SDL_CreateThread</b>() as the new thread's entry point.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
typedef int (SDLCALL *SDL_ThreadFunction) (void *data);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>what was passed as <b>data</b> to <b>SDL_CreateThread</b>().  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a value that can be reported through <b>SDL_WaitThread</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
