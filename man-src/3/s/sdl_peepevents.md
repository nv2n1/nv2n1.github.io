---
title: "sdl_peepevents(3)"
name: "sdl_peepevents"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_peepevents/"
description: "SDL_PeepEvents – Check the event queue for messages and optionally return them."
---

<p>SDL_PeepEvents – Check the event queue for messages and optionally return them.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
int SDL_PeepEvents(SDL_Event *events, int numevents, SDL_EventAction action, Uint32 minType, Uint32 maxType);</code></pre><h2>DESCRIPTION</h2>
<p><b>action</b> may be any of the following:</p>
<p>• <b>SDL_ADDEVENT</b>: up to <b>numevents</b> events will be added to the back of the event queue.</p>
<p>• <b>SDL_PEEKEVENT</b>: <b>numevents</b> events at the front of the event queue, within the specified minimum and maximum type, will be returned to the caller and will _not_ be removed from the queue. If you pass NULL for <b>events</b>, then <b>numevents</b> is ignored and the total number of matching events will be returned.</p>
<p>• <b>SDL_GETEVENT</b>: up to <b>numevents</b> events at the front of the event queue, within the specified minimum and maximum type, will be returned to the caller and will be removed from the queue.</p>
<p>You may have to call <b>SDL_PumpEvents</b>() before calling this function. Otherwise, the events may not be ready to be filtered when you call <b>SDL_PeepEvents</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>events</i></dt> 
<dd>destination buffer for the retrieved events, may be NULL to leave the events in the queue and return the number of events that would have been stored.</dd> 
<dt><i>numevents</i></dt> 
<dd>if action is <b>SDL_ADDEVENT</b>, the number of events to add back to the event queue; if action is <b>SDL_PEEKEVENT</b> or <b>SDL_GETEVENT</b>, the maximum number of events to retrieve.</dd> 
<dt><i>action</i></dt> 
<dd>action to take; see [Remarks](#remarks) for details.</dd> 
<dt><i>minType</i></dt> 
<dd>minimum value of the event type to be considered; <b>SDL_EVENT_FIRST</b> is a safe choice.</dd> 
<dt><i>maxType</i></dt> 
<dd>maximum value of the event type to be considered; <b>SDL_EVENT_LAST</b> is a safe choice.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of events actually stored or -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_pollevent/">SDL_PollEvent</a></b>(3), <b><a href="/docs/linux/man/3-sdl_pumpevents/">SDL_PumpEvents</a></b>(3), <b><a href="/docs/linux/man/3-sdl_pushevent/">SDL_PushEvent</a></b>(3)</p>
