---
title: "SDL_SetInitialized(3)"
name: "sdl_setinitialized"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setinitialized/"
description: "SDL_SetInitialized – Finish an initialization state transition."
---

<p>SDL_SetInitialized – Finish an initialization state transition.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mutex.h&gt;
void SDL_SetInitialized(SDL_InitState *state, bool initialized);</code></pre><h2>DESCRIPTION</h2>
<p>This function sets the status of the passed in state to <b>SDL_INIT_STATUS_INITIALIZED</b> or <b>SDL_INIT_STATUS_UNINITIALIZED</b> and allows any threads waiting for the status to proceed.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>state</i></dt> 
<dd>the initialization state to check.</dd> 
<dt><i>initialized</i></dt> 
<dd>the new initialization state.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ShouldInit</b>(3), <b>SDL_ShouldQuit</b>(3)</p>
