---
title: "SDL_DropEvent(3)"
name: "sdl_dropevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_dropevent/"
description: "SDL_DropEvent – An event used to drop text or request a file open by the system (event.drop.*)"
---

<p>SDL_DropEvent – An event used to drop text or request a file open by the system (event.drop.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_DropEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_DROP_BEGIN or SDL_EVENT_DROP_FILE or SDL_EVENT_DROP_TEXT or SDL_EVENT_DROP_COMPLETE or SDL_EVENT_DROP_POSITION */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID;    /**&lt; The window that was dropped on, if any */
    float x;            /**&lt; X coordinate, relative to window (not on begin) */
    float y;            /**&lt; Y coordinate, relative to window (not on begin) */
    const char *source; /**&lt; The source app that sent this drop event, or NULL if that isn't available */
    const char *data;   /**&lt; The text for SDL_EVENT_DROP_TEXT and the file name for SDL_EVENT_DROP_FILE, NULL for other events */
} SDL_DropEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
