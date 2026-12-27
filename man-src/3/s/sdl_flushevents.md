---
title: "SDL_FlushEvents(3)"
name: "sdl_flushevents"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_flushevents/"
description: "SDL_FlushEvents – Clear events of a range of types from the event queue."
---

<p>SDL_FlushEvents – Clear events of a range of types from the event queue.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
void SDL_FlushEvents(Uint32 minType, Uint32 maxType);</code></pre><h2>DESCRIPTION</h2>
<p>This will unconditionally remove any events from the queue that are in the range of <b>minType</b> to <b>maxType</b>, inclusive. If you need to remove a single event type, use <b>SDL_FlushEvent</b>() instead.</p>
<p>It's also normal to just ignore events you don't care about in your event loop without calling this function.</p>
<p>This function only affects currently queued events. If you want to make sure that all pending OS events are flushed, you can call <b>SDL_PumpEvents</b>() on the main thread immediately before the flush call.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>minType</i></dt> 
<dd>the low end of event type to be cleared, inclusive; see <b>SDL_EventType</b> for details.</dd> 
<dt><i>maxType</i></dt> 
<dd>the high end of event type to be cleared, inclusive; see <b>SDL_EventType</b> for details.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_FlushEvent</b>(3)</p>
