---
title: "sdl_pushevent(3)"
name: "sdl_pushevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pushevent/"
description: "SDL_PushEvent – Add an event to the event queue."
---

<p>SDL_PushEvent – Add an event to the event queue.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
bool SDL_PushEvent(SDL_Event *event);</code></pre><h2>DESCRIPTION</h2>
<p>The event queue can actually be used as a two way communication channel. Not only can events be read from the queue, but the user can also push their own events onto it. <b>event</b> is a pointer to the event structure you wish to push onto the queue. The event is copied into the queue, and the caller may dispose of the memory pointed to after <b>SDL_PushEvent</b>() returns.</p>
<p>Note: Pushing device input events onto the queue doesn't modify the state of the device within SDL.</p>
<p>Note: Events pushed onto the queue with <b>SDL_PushEvent</b>() get passed through the event filter but events added with <b>SDL_PeepEvents</b>() do not.</p>
<p>For pushing application-specific events, please use <b>SDL_RegisterEvents</b>() to get an event type that does not conflict with other code that also wants its own custom event types.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>event</i></dt> 
<dd>the <b>SDL_Event</b> to be added to the queue.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success, false if the event was filtered or on failure; call <b>SDL_GetError</b>() for more information. A common reason for error is the event queue being full.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_peepevents/">SDL_PeepEvents</a></b>(3), <b><a href="/docs/linux/man/3-sdl_pollevent/">SDL_PollEvent</a></b>(3), <b>SDL_RegisterEvents</b>(3)</p>
