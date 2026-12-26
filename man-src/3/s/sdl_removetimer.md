---
title: "sdl_removetimer(3)"
name: "sdl_removetimer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_removetimer/"
description: "SDL_RemoveTimer – Remove a timer created with SDL_AddTimer()."
---

<p>SDL_RemoveTimer – Remove a timer created with <b>SDL_AddTimer</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_timer.h&gt;
bool SDL_RemoveTimer(SDL_TimerID id);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>id</i></dt> 
<dd>the ID of the timer to remove.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_addtimer/">SDL_AddTimer</a></b>(3)</p>
