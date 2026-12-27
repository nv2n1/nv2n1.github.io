---
title: "SDL_ResetLogPriorities(3)"
name: "sdl_resetlogpriorities"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_resetlogpriorities/"
description: "SDL_ResetLogPriorities – Reset all priorities to default."
---

<p>SDL_ResetLogPriorities – Reset all priorities to default.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_log.h&gt;
void SDL_ResetLogPriorities(void);</code></pre><h2>DESCRIPTION</h2>
<p>This is called by <b>SDL_Quit</b>().</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetLogPriorities</b>(3), <b>SDL_SetLogPriority</b>(3)</p>
