---
title: "SDL_ShouldQuit(3)"
name: "sdl_shouldquit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_shouldquit/"
description: "SDL_ShouldQuit – Return whether cleanup should be done."
---

<p>SDL_ShouldQuit – Return whether cleanup should be done.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
bool SDL_ShouldQuit(SDL_InitState *state);</code></pre><h2>DESCRIPTION</h2>
<p>This function checks the passed in state and if cleanup should be done, sets the status to <b>SDL_INIT_STATUS_UNINITIALIZING</b> and returns true.</p>
<p>If this function returns true, the calling code must call <b>SDL_SetInitialized</b>() to complete the cleanup.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>state</i></dt> 
<dd>the initialization state to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if cleanup needs to be done, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetInitialized</b>(3), <b>SDL_ShouldInit</b>(3)</p>
