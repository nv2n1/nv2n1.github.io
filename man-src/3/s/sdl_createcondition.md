---
title: "SDL_CreateCondition(3)"
name: "sdl_createcondition"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_createcondition/"
description: "SDL_CreateCondition – Create a condition variable."
---

<p>SDL_CreateCondition – Create a condition variable.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
SDL_Condition * SDL_CreateCondition(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns a new condition variable or NULL on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_BroadcastCondition</b>(3), <b>SDL_SignalCondition</b>(3), <b>SDL_WaitCondition</b>(3), <b>SDL_WaitConditionTimeout</b>(3), <b>SDL_DestroyCondition</b>(3)</p>
