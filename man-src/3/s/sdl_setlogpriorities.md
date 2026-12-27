---
title: "SDL_SetLogPriorities(3)"
name: "sdl_setlogpriorities"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setlogpriorities/"
description: "SDL_SetLogPriorities – Set the priority of all log categories."
---

<p>SDL_SetLogPriorities – Set the priority of all log categories.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_log.h&gt;
void SDL_SetLogPriorities(SDL_LogPriority priority);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>priority</i></dt> 
<dd>the <b>SDL_LogPriority</b> to assign.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ResetLogPriorities</b>(3), <b>SDL_SetLogPriority</b>(3)</p>
