---
title: "SDL_SetLinuxThreadPriorityAndPolicy(3)"
name: "sdl_setlinuxthreadpriorityandpolicy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setlinuxthreadpriorityandpolicy/"
description: "SDL_SetLinuxThreadPriorityAndPolicy – Sets the priority (not nice level) and scheduling policy for a thread."
---

<p>SDL_SetLinuxThreadPriorityAndPolicy – Sets the priority (not nice level) and scheduling policy for a thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
bool SDL_SetLinuxThreadPriorityAndPolicy(Sint64 threadID, int sdlPriority, int schedPolicy);</code></pre><h2>DESCRIPTION</h2>
<p>This uses setpriority() if possible, and RealtimeKit if available.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>threadID</i></dt> 
<dd>the Unix thread ID to change priority of.</dd> 
<dt><i>sdlPriority</i></dt> 
<dd>the new <b>SDL_ThreadPriority</b> value.</dd> 
<dt><i>schedPolicy</i></dt> 
<dd>the new scheduling policy (SCHED_FIFO, SCHED_RR, SCHED_OTHER, etc...).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
