---
title: "SDL_GetWindowFromEvent(3)"
name: "sdl_getwindowfromevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowfromevent/"
description: "SDL_GetWindowFromEvent – Get window associated with an event."
---

<p>SDL_GetWindowFromEvent – Get window associated with an event.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
SDL_Window * SDL_GetWindowFromEvent(const SDL_Event *event);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>event</i></dt> 
<dd>an event containing a <b>windowID</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the associated window on success or NULL if there is none.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_pollevent/">SDL_PollEvent</a></b>(3), <b><a href="/docs/linux/man/3-sdl_waitevent/">SDL_WaitEvent</a></b>(3), <b>SDL_WaitEventTimeout</b>(3)</p>
