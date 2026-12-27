---
title: "SDL_SignalCondition(3)"
name: "sdl_signalcondition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_signalcondition/"
description: "SDL_SignalCondition – Restart one of the threads that are waiting on the condition variable."
---

<p>SDL_SignalCondition – Restart one of the threads that are waiting on the condition variable.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
void SDL_SignalCondition(SDL_Condition *cond);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>cond</i></dt> 
<dd>the condition variable to signal.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BroadcastCondition</b>(3), <b>SDL_WaitCondition</b>(3), <b>SDL_WaitConditionTimeout</b>(3)</p>
