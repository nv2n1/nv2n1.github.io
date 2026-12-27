---
title: "SDL_SetLinuxThreadPriority(3)"
name: "sdl_setlinuxthreadpriority"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setlinuxthreadpriority/"
description: "SDL_SetLinuxThreadPriority – Sets the UNIX nice value for a thread."
---

<p>SDL_SetLinuxThreadPriority – Sets the UNIX nice value for a thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_system.h&gt;
bool SDL_SetLinuxThreadPriority(Sint64 threadID, int priority);</code></pre><h2>DESCRIPTION</h2>
<p>This uses setpriority() if possible, and RealtimeKit if available.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>threadID</i></dt> 
<dd>the Unix thread ID to change priority of.</dd> 
<dt><i>priority</i></dt> 
<dd>the new, Unix-specific, priority value.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
