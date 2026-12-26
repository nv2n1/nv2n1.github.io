---
title: "sdl_pollevent(3)"
name: "sdl_pollevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pollevent/"
description: "SDL_PollEvent – Poll for currently pending events."
---

<p>SDL_PollEvent – Poll for currently pending events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
bool SDL_PollEvent(SDL_Event *event);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>event</b> is not NULL, the next event is removed from the queue and stored in the <b>SDL_Event</b> structure pointed to by <b>event</b>.</p>
<p>If <b>event</b> is NULL, it simply returns true if there is an event in the queue, but will not remove it from the queue.</p>
<p>As this function may implicitly call <b>SDL_PumpEvents</b>(), you can only call this function in the thread that initialized the video subsystem.</p>
<p><b>SDL_PollEvent</b>() is the favored way of receiving system events since it can be done from the main loop and does not suspend the main loop while waiting on an event to be posted.</p>
<p>The common practice is to fully process the event queue once every frame, usually as a first step before updating the game's state:</p>

<dl> 
 
<dd> <pre>while (game_is_still_running) {
    SDL_Event event;
    while (SDL_PollEvent(&amp;event)) {  // poll until all events are handled!
        // decide what to do with this event.
    }
    // update game state, draw the current frame
}
    </pre> </dd>
</dl>
<p>Note that Windows (and possibly other platforms) has a quirk about how it handles events while dragging/resizing a window, which can cause this function to block for significant amounts of time. Technical explanations and solutions are discussed on the wiki:</p>
<p>https://wiki.libsdl.org/SDL3/AppFreezeDuringDrag</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>event</i></dt> 
<dd>the <b>SDL_Event</b> structure to be filled with the next event from the queue, or NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if this got an event or false if there are none available.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_pushevent/">SDL_PushEvent</a></b>(3), <b><a href="/docs/linux/man/3-sdl_waitevent/">SDL_WaitEvent</a></b>(3), <b>SDL_WaitEventTimeout</b>(3)</p>
