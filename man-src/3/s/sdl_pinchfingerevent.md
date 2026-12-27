---
title: "SDL_PinchFingerEvent(3)"
name: "sdl_pinchfingerevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_pinchfingerevent/"
description: "SDL_PinchFingerEvent – Pinch event structure (event.pinch.*)"
---

<p>SDL_PinchFingerEvent – Pinch event structure (event.pinch.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_PinchFingerEvent
{
    SDL_EventType type; /**&lt; ::SDL_EVENT_PINCH_BEGIN or ::SDL_EVENT_PINCH_UPDATE or ::SDL_EVENT_PINCH_END */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    float scale;        /**&lt; The scale change since the last SDL_EVENT_PINCH_UPDATE. Scale &lt; 1 is "zoom out". Scale &gt; 1 is "zoom in". */
    SDL_WindowID windowID; /**&lt; The window underneath the finger, if any */
} SDL_PinchFingerEvent;</code></pre>
