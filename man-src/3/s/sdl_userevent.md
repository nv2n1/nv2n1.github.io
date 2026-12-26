---
title: "sdl_userevent(3)"
name: "sdl_userevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_userevent/"
description: "SDL_UserEvent – A user-defined event type (event.user.*)"
---

<p>SDL_UserEvent – A user-defined event type (event.user.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_UserEvent
{
    Uint32 type;        /**&lt; SDL_EVENT_USER through SDL_EVENT_LAST, Uint32 because these are not in the SDL_EventType enumeration */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID; /**&lt; The associated window if any */
    Sint32 code;        /**&lt; User defined event code */
    void *data1;        /**&lt; User defined data pointer */
    void *data2;        /**&lt; User defined data pointer */
} SDL_UserEvent;</code></pre><h2>DESCRIPTION</h2>
<p>This event is unique; it is never created by SDL, but only by the application. The event can be pushed onto the event queue using <b>SDL_PushEvent</b>(). The contents of the structure members are completely up to the programmer; the only requirement is that '''type''' is a value obtained from <b>SDL_RegisterEvents</b>().</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
