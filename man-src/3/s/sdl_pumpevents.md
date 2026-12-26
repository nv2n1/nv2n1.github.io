---
title: "sdl_pumpevents(3)"
name: "sdl_pumpevents"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pumpevents/"
description: "SDL_PumpEvents – Pump the event loop, gathering events from the input devices."
---

<p>SDL_PumpEvents – Pump the event loop, gathering events from the input devices.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
void SDL_PumpEvents(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function updates the event queue and internal input device state.</p>
<p><b>SDL_PumpEvents</b>() gathers all the pending input information from devices and places it in the event queue. Without calls to <b>SDL_PumpEvents</b>() no events would ever be placed on the queue. Often the need for calls to <b>SDL_PumpEvents</b>() is hidden from the user since <b>SDL_PollEvent</b>() and <b>SDL_WaitEvent</b>() implicitly call <b>SDL_PumpEvents</b>(). However, if you are not polling or waiting for events (e.g. you are filtering them), then you must call <b>SDL_PumpEvents</b>() to force an event queue update.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_pollevent/">SDL_PollEvent</a></b>(3), <b><a href="/docs/linux/man/3-sdl_waitevent/">SDL_WaitEvent</a></b>(3)</p>
