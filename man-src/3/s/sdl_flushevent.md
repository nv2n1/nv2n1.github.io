---
title: "SDL_FlushEvent(3)"
name: "sdl_flushevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_flushevent/"
description: "SDL_FlushEvent – Clear events of a specific type from the event queue."
---

<p>SDL_FlushEvent – Clear events of a specific type from the event queue.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
void SDL_FlushEvent(Uint32 type);</code></pre><h2>DESCRIPTION</h2>
<p>This will unconditionally remove any events from the queue that match <b>type</b>. If you need to remove a range of event types, use <b>SDL_FlushEvents</b>() instead.</p>
<p>It's also normal to just ignore events you don't care about in your event loop without calling this function.</p>
<p>This function only affects currently queued events. If you want to make sure that all pending OS events are flushed, you can call <b>SDL_PumpEvents</b>() on the main thread immediately before the flush call.</p>
<p>If you have user events with custom data that needs to be freed, you should use <b>SDL_PeepEvents</b>() to remove and clean up those events before calling this function.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>type</i></dt> 
<dd>the type of event to be cleared; see <b>SDL_EventType</b> for details.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_FlushEvents</b>(3)</p>
