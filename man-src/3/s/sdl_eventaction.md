---
title: "SDL_EventAction(3)"
name: "sdl_eventaction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_eventaction/"
description: "SDL_EventAction – The type of action to request from SDL_PeepEvents()."
---

<p>SDL_EventAction – The type of action to request from <b>SDL_PeepEvents</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef enum SDL_EventAction
{
    SDL_ADDEVENT,  /**&lt; Add events to the back of the queue. */
    SDL_PEEKEVENT, /**&lt; Check but don't remove events from the queue front. */
    SDL_GETEVENT   /**&lt; Retrieve/remove events from the front of the queue. */
} SDL_EventAction;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
