---
title: "SDL_ShouldInit(3)"
name: "sdl_shouldinit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_shouldinit/"
description: "SDL_ShouldInit – Return whether initialization should be done."
---

<p>SDL_ShouldInit – Return whether initialization should be done.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
bool SDL_ShouldInit(SDL_InitState *state);</code></pre><h2>DESCRIPTION</h2>
<p>This function checks the passed in state and if initialization should be done, sets the status to <b>SDL_INIT_STATUS_INITIALIZING</b> and returns true. If another thread is already modifying this state, it will wait until that's done before returning.</p>
<p>If this function returns true, the calling code must call <b>SDL_SetInitialized</b>() to complete the initialization.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>state</i></dt> 
<dd>the initialization state to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if initialization needs to be done, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetInitialized</b>(3), <b>SDL_ShouldQuit</b>(3)</p>
