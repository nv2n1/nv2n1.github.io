---
title: "sdl_joyaxisevent(3)"
name: "sdl_joyaxisevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_joyaxisevent/"
description: "SDL_JoyAxisEvent – Joystick axis motion event structure (event.jaxis.*)"
---

<p>SDL_JoyAxisEvent – Joystick axis motion event structure (event.jaxis.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_JoyAxisEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_JOYSTICK_AXIS_MOTION */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_JoystickID which; /**&lt; The joystick instance id */
    Uint8 axis;         /**&lt; The joystick axis index */
    Uint8 padding1;
    Uint8 padding2;
    Uint8 padding3;
    Sint16 value;       /**&lt; The axis value (range: -32768 to 32767) */
    Uint16 padding4;
} SDL_JoyAxisEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
