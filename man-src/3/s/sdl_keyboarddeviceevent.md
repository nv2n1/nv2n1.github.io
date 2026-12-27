---
title: "SDL_KeyboardDeviceEvent(3)"
name: "sdl_keyboarddeviceevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_keyboarddeviceevent/"
description: "SDL_KeyboardDeviceEvent – Keyboard device event structure (event.kdevice.*)"
---

<p>SDL_KeyboardDeviceEvent – Keyboard device event structure (event.kdevice.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_KeyboardDeviceEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_KEYBOARD_ADDED or SDL_EVENT_KEYBOARD_REMOVED */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_KeyboardID which;   /**&lt; The keyboard instance id */
} SDL_KeyboardDeviceEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
