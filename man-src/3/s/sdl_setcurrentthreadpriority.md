---
title: "SDL_SetCurrentThreadPriority(3)"
name: "sdl_setcurrentthreadpriority"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setcurrentthreadpriority/"
description: "SDL_SetCurrentThreadPriority – Set the priority for the current thread."
---

<p>SDL_SetCurrentThreadPriority – Set the priority for the current thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
bool SDL_SetCurrentThreadPriority(SDL_ThreadPriority priority);</code></pre><h2>DESCRIPTION</h2>
<p>Note that some platforms will not let you alter the priority (or at least, promote the thread to a higher priority) at all, and some require you to be an administrator account. Be prepared for this to fail.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>priority</i></dt> 
<dd>the <b>SDL_ThreadPriority</b> to set.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
