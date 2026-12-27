---
title: "SDL_KillProcess(3)"
name: "sdl_killprocess"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_killprocess/"
description: "SDL_KillProcess – Stop a process."
---

<p>SDL_KillProcess – Stop a process.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_process.h&gt;
bool SDL_KillProcess(SDL_Process *process, bool force);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>process</i></dt> 
<dd>The process to stop.</dd> 
<dt><i>force</i></dt> 
<dd>true to terminate the process immediately, false to try to stop the process gracefully. In general you should try to stop the process gracefully first as terminating a process may leave it with half-written data or in some other unstable state.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreateProcess</b>(3), <b>SDL_CreateProcessWithProperties</b>(3), <b>SDL_WaitProcess</b>(3), <b>SDL_DestroyProcess</b>(3)</p>
